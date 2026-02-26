from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding

# Carrega chave privada B
with open("priv_B.pem", "rb") as f:
    priv_B = serialization.load_pem_private_key(f.read(), password=None)

# Carrega chave pública A
with open("pub_A.pem", "rb") as f:
    pub_A = serialization.load_pem_public_key(f.read())

with open("mensagem.enc", "rb") as f:
    ciphertext = f.read()

with open("assinatura.sig", "rb") as f:
    assinatura = f.read()

# Descriptografa
mensagem = priv_B.decrypt(
    ciphertext,
    padding.OAEP(
        mgf=padding.MGF1(hashes.SHA256()),
        algorithm=hashes.SHA256(),
        label=None
    )
)

# Verifica assinatura
try:
    pub_A.verify(
        assinatura,
        mensagem,
        padding.PSS(
            mgf=padding.MGF1(hashes.SHA256()),
            salt_length=padding.PSS.MAX_LENGTH
        ),
        hashes.SHA256()
    )

    print("✅ Mensagem recebida e autêntica")
    print("Mensagem:", mensagem.decode())

except Exception:
    print("❌ Assinatura inválida")