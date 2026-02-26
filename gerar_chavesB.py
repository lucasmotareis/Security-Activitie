from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.primitives import serialization

priv_B = rsa.generate_private_key(
    public_exponent=65537,
    key_size=2048
)
pub_B = priv_B.public_key()

with open("priv_B.pem", "wb") as f:
    f.write(
        priv_B.private_bytes(
            serialization.Encoding.PEM,
            serialization.PrivateFormat.TraditionalOpenSSL,
            serialization.NoEncryption()
        )
    )

with open("pub_B.pem", "wb") as f:
    f.write(
        pub_B.public_bytes(
            serialization.Encoding.PEM,
            serialization.PublicFormat.SubjectPublicKeyInfo
        )
    )

print("🔐 Chaves do Usuário B geradas")