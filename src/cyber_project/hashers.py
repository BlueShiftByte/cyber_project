import base64

from django.contrib.auth.hashers import BasePasswordHasher

class SuperAmazingHasher(BasePasswordHasher):
    algorithm="super1"

    def verify(self, password, encoded):
        alg, rest = encoded.split("$", 1)
        assert alg == self.algorithm
        if (base64.decodebytes(rest.encode("ascii")).decode("ascii") == password):
            return True
        return False

    def decode(self, encoded):
        return {
            "algorithm": self.algorithm,
            "hash": encoded,
            "salt": None,
        }

    def encode(self, password, salt):
        hash = password.encode("ascii")
        hash = base64.b64encode(hash).decode("ascii").strip()
        return (self.algorithm + "$" + hash)

    def safe_summary(self, encoded):
        # How it's done in django's source code kinda not really, couldn't get it to work properly
        decoded = self.decode(encoded)
        return {
            ("algorithm"): decoded["algorithm"],
            ("hash"): hash,
        }


    def harden_runtime(self, password, encoded):
        pass
