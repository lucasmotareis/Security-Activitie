from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.primitives import serialization

priv_A = rsa.generate_private_key(
    public_exponent=65537,
    key_size=2048
)
pub_A = priv_A.public_key()

with open("priv_A.pem", "wb") as f:
    f.write(
        priv_A.private_bytes(
            serialization.Encoding.PEM,
            serialization.PrivateFormat.TraditionalOpenSSL,
            serialization.NoEncryption()
        )
    )

with open("pub_A.pem", "wb") as f:
    f.write(
        pub_A.public_bytes(
            serialization.Encoding.PEM,
            serialization.PublicFormat.SubjectPublicKeyInfo
        )
    )

print("🔐 Chaves do Usuário A geradas")