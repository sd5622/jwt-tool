import json
import unittest

import jwt_tool as jwt


def make_token(payload: dict) -> str:
    def enc(obj):
        raw = json.dumps(obj).encode()
        import base64
        return base64.urlsafe_b64encode(raw).rstrip(b"=").decode()
    return f"{enc({'alg': 'HS256'})}.{enc(payload)}.sig"


class TestJwt(unittest.TestCase):
    def test_decode_roundtrip(self):
        token = make_token({"sub": "42", "exp": 1893456000})
        decoded = jwt.decode(token)
        self.assertEqual(decoded["payload"]["sub"], "42")
        self.assertEqual(decoded["header"]["alg"], "HS256")

    def test_rejects_garbage(self):
        with self.assertRaises(ValueError):
            jwt.decode("not.a.jwt")


if __name__ == "__main__":
    unittest.main()
