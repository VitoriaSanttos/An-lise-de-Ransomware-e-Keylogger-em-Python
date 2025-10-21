# Estudo de Caso: Análise de Ransomware e Keylogger em Python

**Autor:** Vitoria Santos 
**Data de Execução:** Outubro de 2025  
**GitHub:** [Vitoria Santos](https://github.com/VitoriaSanttos)  
**LinkedIn:** [Vitoria Santos](https://www.linkedin.com/in/vitoria-santos01)

---

## ⚠️ AVISO LEGAL E ÉTICO IMPORTANTE ⚠️

> Este projeto foi desenvolvido **com fins estritamente educacionais** e em um **ambiente de laboratório controlado e isolado**.  
> O objetivo é compreender o funcionamento de malwares como *ransomware* e *keyloggers* para desenvolver melhores estratégias de defesa e prevenção.

A criação, utilização ou distribuição de malware para atacar sistemas de terceiros é **ilegal**, **antiética** e pode resultar em **severas consequências legais**.  
**Não utilize este código em qualquer máquina que não seja de sua propriedade e que não esteja em um ambiente de teste isolado.**  
A autora **não se responsabiliza por qualquer uso indevido deste material**.

---

## 1. Resumo do Projeto

Este repositório contém implementações básicas de um **ransomware** e de **dois tipos de keylogger**, desenvolvidos em Python.  
O objetivo deste estudo é analisar, de forma prática, os mecanismos por trás dessas ameaças cibernéticas, incluindo:

- **Ransomware:** Como funciona o processo de criptografia de arquivos e a geração de uma chave de resgate.  
- **Keylogger:** Como é possível capturar as teclas digitadas por um usuário e como esses dados podem ser exfiltrados.

Este estudo serve como base para entender a **urgência e a importância das medidas de segurança defensivas**.

---

## 2. Ferramentas e Bibliotecas Utilizadas

**Linguagem:** Python 3

**Bibliotecas Principais:**
- `cryptography` → Para as funções de criptografia e descriptografia simétrica.  
- `pynput` → Para a captura de eventos do teclado (*keylogger*).  
- `smtplib` e `email` → Para o envio dos dados capturados por e-mail.  
- `os` → Para manipulação de arquivos e diretórios.

---

## 3. Análise do Funcionamento

### 3.1. Ransomware (`ransomware_educacional.py`)

O ransomware implementado utiliza um método de **criptografia simétrica**, ou seja, a mesma chave usada para criptografar os arquivos é a única capaz de descriptografá-los.  
Em um ataque real, o criminoso manteria essa chave em segredo até que o resgate fosse pago.

#### Fluxo do Script:
1. **Geração de Chave:**  
   Uma chave de criptografia simétrica única é gerada usando `Fernet` da biblioteca `cryptography`.  
   Esta chave é o segredo para "trancar" e "destrancar" os arquivos.

2. **Varredura de Arquivos:**  
   O script varre um diretório alvo (uma pasta de teste) para listar todos os arquivos a serem criptografados.

3. **Criptografia:**  
   Cada arquivo encontrado é lido, seu conteúdo é criptografado com a chave gerada e o arquivo original é sobrescrito com a versão cifrada.

4. **Mensagem de Resgate:**  
   Um arquivo de texto (`ME LEIA.txt`) é criado, instruindo a “vítima” sobre o que aconteceu e como (hipoteticamente) recuperar seus arquivos.

---

### 3.2. Keylogger (`keylogger_local.pyw` e `keylogger_email.py`)

O keylogger monitora e registra todas as teclas pressionadas no sistema.  
Foram implementadas duas versões para demonstrar diferentes formas de exfiltração de dados:

#### Keylogger Local (`keylogger_local.pyw`)
- Utiliza a biblioteca `pynput` para “escutar” os eventos do teclado.  
- Cada tecla pressionada é registrada e salva sequencialmente em um arquivo de log (`keylog.txt`).  
- A extensão `.pyw` é usada para que o script seja executado em **segundo plano no Windows**, sem abrir uma janela de terminal.

#### Keylogger com Envio por E-mail (`keylogger_email.py`)
- Funciona de forma semelhante, capturando as teclas digitadas.  
- Em vez de salvar localmente, acumula os logs em memória e periodicamente envia os dados por **e-mail**, permitindo a **exfiltração remota**.

---

## 4. Medidas de Prevenção e Defesa (O Mais Importante)

### Observação Importante: Ação do Antivírus na Prática

Um ponto crucial observado durante este projeto foi a **reação imediata do software de segurança nativo do Windows**.  
Ao salvar o script `ransomware_educacional.py`, o **Microsoft Defender** entrou em ação instantaneamente, como mostram as evidências a seguir:

- **Detecção e Alerta:** O antivírus identificou o arquivo como uma **ameaça grave**, classificando-o especificamente como `"Trojan:Python/FileCoder.AD!MTB"`.  
- **Ação Imediata:** O arquivo foi automaticamente **bloqueado** e colocado em **quarentena** para impedir sua execução e proteger o sistema.

Essa detecção não ocorreu por uma simples assinatura, mas sim por **análise heurística e de comportamento**.  
O antivírus identificou padrões suspeitos no código — como a importação de bibliotecas de criptografia e funções para **varrer e modificar arquivos em massa** — que são característicos de um ransomware do tipo *FileCoder*.

Essa experiência prática é a demonstração perfeita da importância de se ter um **antivírus ativo e atualizado**, sendo a primeira e mais essencial linha de defesa contra ameaças reais.

---

### Recomendações Essenciais de Segurança

- **Backups Regulares e Isolados:**  
  A defesa mais eficaz contra ransomware. Mantenha backups de seus arquivos importantes em um local desconectado da sua rede principal (ex: HD externo, nuvem com versionamento).

- **Software Antivírus e Antimalware:**  
  Como demonstrado na prática, mantenha um bom software de segurança sempre ativo e atualizado.

- **Cuidado com Phishing e E-mails Suspeitos:**  
  A maioria dos malwares entra nos sistemas por meio de anexos ou links maliciosos. Desconfie de remetentes desconhecidos.

- **Manter o Sistema Operacional e Softwares Atualizados:**  
  As atualizações frequentemente corrigem falhas de segurança que poderiam ser exploradas por malwares.

- **Firewall Ativo:**  
  Um firewall pode bloquear comunicações não autorizadas, impedindo que um keylogger envie os dados capturados para um atacante.

- **Autenticação de Dois Fatores (2FA):**  
  Mesmo que um keylogger capture sua senha, o 2FA adiciona uma camada extra de segurança que impede o acesso não autorizado.

---

**Conclusão:**  
Este estudo reforça a importância da **cibersegurança defensiva** e do conhecimento técnico sobre ameaças cibernéticas para **melhorar as estratégias de proteção** e **responder de forma proativa** a ataques digitais.

---