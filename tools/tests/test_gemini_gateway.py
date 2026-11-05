"""Regression tests for malformed Gateway batches and safe CSV resume."""
import io
import json
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch
from urllib.error import HTTPError

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import translate_csv_gemini_proxy as gateway
import apply_csv_editorial_overrides as overrides


def requested_rows(payload):
    prompt = payload["contents"][0]["parts"][0]["text"]
    return json.JSONDecoder().raw_decode(prompt[prompt.index('[{"id":'):])[0]


def answer(*parts, finish_reason="STOP"):
    return {"candidates": [{"finishReason": finish_reason, "content": {"parts": list(parts)}}]}


class GatewayRecoveryTests(unittest.TestCase):
    def test_terminal_preview_retains_dynamic_tag_markers(self):
        self.assertEqual(
            gateway.display_text("Look at {TAG:0e007d000500020000cd}."),
            "Look at ⟦TAG⟧."
        )

    def test_split_truncated_and_malformed_output_with_stable_row_mapping(self):
        chunk = [(i, {"label": str(i), "source": f"Source {i}"}) for i in range(35)]
        sizes = []

        def proxy(_endpoint, _key, payload, _password):
            rows = requested_rows(payload)
            sizes.append(len(rows))
            if len(rows) == 35:
                return answer(finish_reason="MAX_TOKENS")
            if len(rows) > 9:
                return answer({"text": '[{"id":0,'})
            result = json.dumps([{"id": row["id"], "proposal": f"Dịch {row['label']}"}
                                 for row in reversed(rows)])
            return answer({"thought": True, "text": "Thinking"},
                          {"text": result[:10]}, {"text": result[10:]})

        stderr = io.StringIO()
        with patch.object(gateway, "call_gemini_proxy", side_effect=proxy), redirect_stderr(stderr):
            _, _, results = gateway.process_batch_task(
                (1, chunk), "https://example.test", ["m1", "m2"], "", None, 0)
        self.assertEqual(sizes, [35, 17, 8, 9, 18, 9, 9])
        self.assertEqual(results, [(f"Dịch {i}", "m1") for i in range(35)])
        self.assertIn("MAX_TOKENS", stderr.getvalue())
        self.assertIn("JSON lỗi tại dòng", stderr.getvalue())

    def test_retry_only_failed_integrity_rows_and_resume_pending_checkpoint(self):
        calls = []
        sources = ["Hello", "{TAG:00}{TAG:00}Hello", "\ue000Hello"]
        tagged = "{TAG:00}{TAG:00}Xin chào"
        glyph = "\ue000Xin chào"
        responses = [["Xin chào", "{TAG:00}Xin chào", "Xin chào"],
                     [tagged, "Vẫn thiếu glyph"], [glyph]]

        def proxy(endpoint, _key, payload, _password):
            rows = requested_rows(payload)
            calls.append((endpoint, [row["label"] for row in rows]))
            proposals = responses.pop(0)
            return answer({"text": json.dumps([
                {"id": row["id"], "proposal": proposal} for row, proposal in zip(rows, proposals)
            ])})

        with tempfile.TemporaryDirectory() as tmp:
            source, output = Path(tmp) / "all.csv", Path(tmp) / "all.edited.v5.csv"
            gateway.write_checkpoint(source, [
                {"file": "Example.msbt.json", "label": str(i), "source": text}
                for i, text in enumerate(sources)
            ])
            args = (source, output, "https://example.test", ["m1", "m2"], "")
            with patch.object(gateway, "call_gemini_proxy", side_effect=proxy), \
                    redirect_stderr(io.StringIO()), redirect_stdout(io.StringIO()):
                self.assertEqual(gateway.process_csv(*args, delay_between_batches=0), 1)
                saved = list(gateway.csv_rows(output))
                self.assertEqual([row["status"] for row in saved], ["draft", "draft", "pending"])
                self.assertEqual([row["proposal"] for row in saved], ["Xin chào", tagged, "Xin chào"])
                self.assertIn("glyph", saved[2]["notes"])
                self.assertEqual(gateway.process_csv(*args, delay_between_batches=0), 0)
                resumed = list(gateway.csv_rows(output))
                self.assertEqual(resumed[:2], saved[:2])
                self.assertEqual(resumed[2]["proposal"], glyph)
        self.assertEqual(calls, [
            ("https://example.test/models/m1:generateContent", ["0", "1", "2"]),
            ("https://example.test/models/m2:generateContent", ["1", "2"]),
            ("https://example.test/models/m1:generateContent", ["2"]),
        ])

    def test_rate_limit_does_not_trigger_batch_splitting(self):
        chunk = [(i, {"label": str(i), "source": "Hello"}) for i in range(3)]
        rate_limit = HTTPError("https://example.test", 429, "rate limit", None, None)
        with patch.object(gateway, "call_gemini_proxy", side_effect=rate_limit) as proxy, \
                redirect_stderr(io.StringIO()):
            _, _, results = gateway.process_batch_task(
                (1, chunk), "https://example.test", ["m1", "m2"], "", None, 0)
        self.assertEqual(proxy.call_count, 2)
        self.assertEqual(results, [(None, None)] * 3)

    def test_cranky_voice_is_prompted_and_retried_before_checkpointing(self):
        chunk = [(0, {
            "file": "TalkNNpc_USen/B3_Ko/Free/example.msbt.json",
            "label": "1", "source": "I feel itchy."
        })]
        requests = []

        def proxy(_endpoint, _key, payload, _password):
            requests.append(requested_rows(payload))
            proposal = "Tớ thấy ngứa, ạ." if len(requests) == 1 else "Bác thấy ngứa."
            return answer({"text": json.dumps([{"id": 0, "proposal": proposal}])})

        with patch.object(gateway, "call_gemini_proxy", side_effect=proxy), \
                redirect_stderr(io.StringIO()):
            _, _, results = gateway.process_batch_task(
                (1, chunk), "https://example.test", ["m1", "m2"], "", None, 0)
        self.assertIn("Cranky", requests[0][0]["voice"])
        self.assertEqual(results, [("Bác thấy ngứa.", "m2")])

    def test_editorial_override_survives_a_gateway_resume(self):
        source_text = "{TAG:0000}Hello"
        translated = "{TAG:0000}Xin chào"
        editorial = "{TAG:0000}Chào bạn"

        def proxy(_endpoint, _key, payload, _password):
            rows = requested_rows(payload)
            return answer({"text": json.dumps([
                {"id": row["id"], "proposal": translated} for row in rows
            ])})

        with tempfile.TemporaryDirectory() as tmp:
            source, output, ledger = (Path(tmp) / name for name in
                                      ("all.csv", "all.edited.csv", "overrides.json"))
            gateway.write_checkpoint(source, [{
                "file": "Example.msbt.json", "label": "1", "source": source_text
            }])
            args = (source, output, "https://example.test", ["m1"], "")
            with patch.object(gateway, "call_gemini_proxy", side_effect=proxy), \
                    redirect_stderr(io.StringIO()), redirect_stdout(io.StringIO()):
                self.assertEqual(gateway.process_csv(*args, delay_between_batches=0), 0)
            ledger.write_text(json.dumps({
                "Example.msbt.json:1": {
                    "file": "Example.msbt.json", "label": "1", "source": source_text,
                    "new_proposal": editorial, "reason": "Editorial correction"
                }
            }), encoding="utf-8")
            self.assertEqual(overrides.apply(output, ledger, write=True), ["Example.msbt.json:1"])
            with patch.object(gateway, "call_gemini_proxy") as resumed_proxy, \
                    redirect_stderr(io.StringIO()), redirect_stdout(io.StringIO()):
                self.assertEqual(gateway.process_csv(*args, delay_between_batches=0), 0)
            resumed_proxy.assert_not_called()
            saved = list(gateway.csv_rows(output))
            self.assertEqual(saved[0]["proposal"], editorial)
            self.assertTrue(saved[0]["notes"].startswith(overrides.EDITORIAL_MARKER))
