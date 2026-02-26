from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding

# Carrega chave privada A
with open("priv_A.pem", "rb") as f:
    priv_A = serialization.load_pem_private_key(f.read(), password=None)

# Carrega chave pública B
with open("pub_B.pem", "rb") as f:
    pub_B = serialization.load_pem_public_key(f.read())

mensagem = b"Dota 2 above all"

# Assina
assinatura = priv_A.sign(
    mensagem,
    padding.PSS(
        mgf=padding.MGF1(hashes.SHA256()),
        salt_length=padding.PSS.MAX_LENGTH
    ),
    hashes.SHA256()
)

# Criptografa
ciphertext = pub_B.encrypt(
    mensagem,
    padding.OAEP(
        mgf=padding.MGF1(hashes.SHA256()),
        algorithm=hashes.SHA256(),
        label=None
    )
)

with open("mensagem.enc", "wb") as f:
    f.write(ciphertext)

with open("assinatura.sig", "wb") as f:
    f.write(assinatura)

print("📨 Mensagem enviada")