# Simulador de Ransomware Educacional (Criptografia e Descriptografia)

Projeto prático desenvolvido durante o curso da **DIO (Digital Innovation One)** com o objetivo de entender, na prática, como funciona o ciclo de criptografia e descriptografia de arquivos em um ambiente controlado e seguro.

> ⚠️ **Aviso Educacional:** Este projeto foi criado **exclusivamente para fins didáticos** em laboratório isolado com arquivos fictícios. Não utilize este código em sistemas ou arquivos de terceiros sem autorização.

---

## 🎯 Objetivo

- Implementar scripts em **Python** usando criptografia simétrica com **Fernet** (`cryptography`).
- Simular a varredura da pasta `test_files/`, a criptografia dos arquivos e a geração da nota simulada `LEIA ISSO.txt`.
- Implementar a restauração completa dos arquivos com `descriptografar.py` utilizando a chave salva localmente em `chave.key`.

---

## 📁 Estrutura do Projeto

```text
Malware/
├── .gitignore
├── README.md
├── ransomware.py
├── descriptografar.py
├── assets/
└── test_files/
    ├── dados_confidenciais.txt
    └── senhas.txt
```

---

## ⚙️ Como Funciona

1. **Chave (`gerar_chave` / `carregar_chave`):** gera uma chave simétrica Fernet e salva em `chave.key`.
2. **Varredura (`encontrar_arquivos`):** percorre recursivamente `test_files/` com `os.walk`, ignorando os scripts e arquivos `.key`.
3. **Criptografia (`criptografar_arquivo`):** lê os bytes de cada arquivo, aplica `Fernet.encrypt()` e sobrescreve o conteúdo.
4. **Nota simulada (`criar_mensagem_resgate`):** gera o arquivo `LEIA ISSO.txt` com o aviso fictício.
5. **Descriptografia (`descriptografar.py`):** carrega `chave.key`, lê os arquivos criptografados e aplica `Fernet.decrypt()` para restaurá-los.

---

## 🖼️ Evidências de Execução

1. **Código do `ransomware.py`:**  
   ![Código do ransomware](assets/01-codigo-ransomware.png)
2. **Nota `LEIA ISSO.txt` gerada:**  
   ![Arquivo LEIA ISSO.txt](assets/02-leia-isso.png)
3. **Chave gerada e execução:**  
   ![Chave gerada](assets/03-chave-gerada.png)
4. **Arquivos criptografados em `test_files/`:**  
   ![Arquivos criptografados](assets/04-arquivos-criptografados.png)
5. **Código do `descriptografar.py`:**  
   ![Código de descriptografia](assets/05-codigo-descriptografar.png)
6. **Restauração concluída no terminal:**  
   ![Restauração concluída](assets/06-restauracao-sucesso.png)

---

## 🚀 Como Executar em Laboratório

```bash
# 1. Instalar a biblioteca necessária
pip install cryptography

# 2. Criptografar os arquivos de teste
python ransomware.py

# 3. Restaurar os arquivos de teste
python descriptografar.py
```

---

## 🛡️ Boas Práticas e Mitigações

- **Não versionar chaves:** `chave.key` está listada no `.gitignore` para evitar exposição acidental.
- **Backups offline:** reduzem o impacto em caso de perda ou sequestro de dados.
- **Menor privilégio:** evite executar scripts desconhecidos ou de teste com permissões de administrador.
