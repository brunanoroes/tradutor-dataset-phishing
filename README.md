# tradutor-dataset-phishing — Tradução do SMS Spam Collection para Português

**Artigo relacionado:** *VeritaPlugin: Uma Extensão de Navegador para Detecção Semântica de Fraudes no Facebook* — Universidade Federal Fluminense (UFF)

**Resumo do artigo.** A Engenharia Social em redes sociais explora vulnerabilidades para
iludir usuários, tornando defesas técnicas tradicionais insuficientes. Este trabalho
apresenta o VeritaPlugin, uma extensão de navegador que detecta fraudes no Facebook por
meio de um pipeline híbrido BERTimbau, RAG determinístico e GPT-4o. A arquitetura opera em
conformidade com a LGPD e o resultado apresenta ao usuário a categoria do golpe,
enquadramento legal e ações recomendadas. Para calibração, foi construído e disponibilizado
o dataset BrScamsFacebook, com 450 instâncias de golpes reais do contexto brasileiro. Na
avaliação técnica, o classificador obteve F1-macro de 0,763 ± 0,034 na validação cruzada
k=5, superando o baseline.

**Resumo do artefato.** Este repositório contém o script de **tradução automática do SMS
Spam Collection para o português**, responsável pela fonte *Externo 2* do dataset
**BrScamsFacebook**. O SMS Spam Collection é uma base clássica de mensagens SMS rotuladas
como *spam* ou *ham*, amplamente usada em pesquisa de detecção de mensagens fraudulentas —
mas disponível apenas em inglês. Como o classificador do VeritaPlugin é o **BERTimbau**,
pré-treinado exclusivamente em português brasileiro, mensagens em inglês seriam inúteis
como dado de treinamento: o modelo não as representaria adequadamente no espaço de
embeddings. O script traduz uma amostra de 300 mensagens via `deep-translator`, alimentando
a categoria **Ataques de Phishing e Roubo de Dados**. A saída versionada,
`dataset_phishing_traduzido.csv`, é o produto efetivamente incorporado ao dataset final.

**Artefato principal:** [VeritaPlugin](https://github.com/brunanoroes/VeritaPlugin)
**Autora:** Bruna Norões — brunanoroes@id.uff.br

---

# Estrutura do readme.md

Este README segue os requisitos mínimos do Comitê Técnico de Artefatos do SBSeg 2026:

| Seção | Conteúdo |
|---|---|
| **Título projeto** | Identificação do artefato, vínculo com o artigo e resumo |
| **Estrutura do readme.md** | Esta seção — mapa do documento e organização do repositório |
| **Selos Considerados** | Selos pleiteados na avaliação |
| **Informações básicas** | Ambiente de execução, funcionamento do script e parâmetros |
| **Dependências** | Versões de linguagem, bibliotecas e serviços de terceiros |
| **Preocupações com segurança** | Conteúdo, privacidade e limitações da tradução automática |
| **Instalação** | Passo a passo para preparar o ambiente |
| **Teste mínimo** | Execução reduzida que demonstra o funcionamento |
| **Experimentos** | Papel deste repositório na composição do dataset |
| **LICENSE** | Licença do artefato |

## Organização do repositório

```
tradutor-dataset-phishing/
├── tradutor.py                        # Script de tradução EN → PT
├── Pasta1.xlsx                        # Entrada — amostra do SMS Spam Collection
├── dataset_phishing_traduzido.csv     # Saída — 300 mensagens traduzidas
├── LICENSE
└── README.md
```

O repositório é minimalista: um script autocontido, o arquivo de entrada e o produto
versionado.

---

# Selos Considerados

Os selos considerados são: **Artefatos Disponíveis (SeloD)** e **Artefatos Funcionais
(SeloF)**.

| Selo | Onde é atendido neste README |
|---|---|
| **Disponíveis (D)** | Repositório público e estável no GitHub, com este README e licença MIT |
| **Funcionais (F)** | Seções *Dependências* (com versões), *Informações básicas* (ambiente), *Instalação* e *Teste mínimo* |

> Este repositório documenta a **origem de parte dos dados** do artefato principal
> [VeritaPlugin](https://github.com/brunanoroes/VeritaPlugin). Ele não sustenta uma
> reivindicação quantitativa própria — ver *Experimentos*.

---

# Informações básicas

## Ambiente de execução

| Item | Especificação |
|---|---|
| Sistema operacional | Windows 11 (também validado em Ubuntu 22.04 LTS) |
| Python | 3.10+ |
| Rede | **Necessária** — o script chama a API de tradução do Google |
| GPU | Não necessária |

## Requisitos de hardware

| Recurso | Mínimo |
|---|---|
| CPU | 2 núcleos x86-64 |
| RAM | 512 MB |
| Disco | 80 MB (dependências) + < 1 MB (saída) |
| Banda | ≈ 5 MB para 300 mensagens |
| Tempo | ≈ 3–5 minutos para 300 mensagens |

## Como o script funciona

```
Pasta1.xlsx  (amostra do SMS Spam Collection)
      │
      ▼
 pandas.read_excel()  →  DataFrame
      │
      ▼
 head(300)  →  recorte das 300 primeiras linhas
      │
      ▼
 Para cada valor da coluna 'Column2':
      ├── se vazio ou NaN → preserva como está
      ├── traduz EN → PT via GoogleTranslator(source='auto', target='pt')
      └── se a tradução falhar → grava "Erro na tradução: <motivo>" na célula
      │
      ▼
 to_csv(encoding='utf-8-sig')  →  dataset_phishing_traduzido.csv
```

### Decisões de projeto relevantes

| Decisão | Motivo |
|---|---|
| Amostra de 300 mensagens | O BrScamsFacebook é balanceado em 75 instâncias por categoria; 300 fornece margem confortável para a curadoria manual posterior sem traduzir a base inteira |
| `source='auto'` | Detecção automática do idioma de origem, tolerando eventuais mensagens já em português na base |
| Preservação de vazios | Células vazias ou `NaN` são mantidas em vez de virarem a string `"nan"` traduzida |
| Erro gravado na própria célula | Falhas de tradução ficam **visíveis e rastreáveis** na saída, em vez de silenciosamente descartadas ou confundidas com texto legítimo |
| `encoding='utf-8-sig'` | Garante que o Excel abra o CSV com a acentuação correta no Windows |

## Parâmetros configuráveis

No topo de `tradutor.py`:

| Constante | Descrição | Valor |
|---|---|---|
| `ARQUIVO_ENTRADA` | Planilha de origem | `'Pasta1.xlsx'` |
| `ARQUIVO_SAIDA` | CSV de destino | `'dataset_phishing_traduzido.csv'` |

Outros valores estão no corpo do script: o recorte `head(300)` e o nome da coluna de texto
`'Column2'`. Para adaptar o script a outro arquivo, ajuste esses dois pontos além das
constantes.

> O script verifica explicitamente se a coluna `'Column2'` existe e encerra com mensagem
> de erro caso contrário, em vez de falhar com um `KeyError` obscuro.

---

# Dependências

## Linguagem e runtime

| Dependência | Versão |
|---|---|
| Python | 3.10+ |
| pip | 22+ |

## Bibliotecas Python

| Biblioteca | Versão testada | Finalidade |
|---|---|---|
| `pandas` | 2.x | Leitura do `.xlsx` e escrita do `.csv` |
| `deep-translator` | 1.11.x | Tradução automática inglês → português (backend Google) |
| `openpyxl` | 3.1.x | Engine de leitura do `.xlsx` (dependência indireta do pandas) |

## Recursos de terceiros

| Recurso | Acesso | Custo |
|---|---|---|
| **API de tradução do Google** (via `deep-translator`) | Endpoint público, sem chave de API | Gratuito |

**Nenhuma chave de API ou credencial é necessária.** Não há custo financeiro.

## Dataset de origem

| Dataset | Origem | Observação |
|---|---|---|
| **SMS Spam Collection** | Kaggle / UCI Machine Learning Repository | A amostra utilizada está versionada como `Pasta1.xlsx`. A base original completa **não é redistribuída** neste repositório, permanecendo sujeita à licença de seus autores |

---

# Preocupações com segurança

A execução deste artefato **não oferece risco à máquina do avaliador**: o script lê uma
planilha local, faz chamadas HTTPS ao serviço de tradução e escreve um CSV no próprio
diretório. Não há privilégios administrativos nem execução de código de terceiros.

## 1. Conteúdo malicioso nos dados

O SMS Spam Collection contém **mensagens fraudulentas reais**, com links, códigos de
resgate, números de telefone premium e endereços de e-mail usados em campanhas de phishing.

> **Não acesse os links nem entre em contato com os números** presentes nos dados. Embora a
> base seja antiga e a maior parte dos endereços esteja inativa, não há garantia disso.

## 2. Dados pessoais de terceiros

As mensagens da base original podem conter nomes, números de telefone e outros
identificadores. A base é pública e amplamente usada em pesquisa, mas o material é
disponibilizado aqui **exclusivamente para fins acadêmicos** e não deve ser usado para
identificar ou contatar indivíduos.

## 3. Qualidade da tradução automática — limitação metodológica

A tradução é automática e **não foi revisada linha a linha**. Isso tem consequência direta
sobre o classificador treinado com esses dados:

- Expressões idiomáticas e gírias de golpe em inglês podem ser traduzidas literalmente,
  produzindo texto que **nenhum golpista brasileiro escreveria**
- O modelo pode aprender padrões da *tradução automática* em vez de padrões reais de
  fraudes em português
- Erros de tradução ficam registrados na própria célula (`"Erro na tradução: ..."`) e
  precisam ser filtrados na curadoria posterior

Esta é uma **limitação reconhecida do trabalho**, e não um defeito do script. Ela é
mitigada — mas não eliminada — pelo fato de o dataset final combinar fontes traduzidas com
material coletado originalmente em português (ver
[ConteudoExtraVeritaPlugin](https://github.com/brunanoroes/ConteudoExtraVeritaPlugin)).

## 4. Dependência de serviço externo

A API de tradução do Google é um serviço de terceiros, sujeito a limite de taxa e a
mudanças sem aviso. Por isso, **a saída está versionada** (`dataset_phishing_traduzido.csv`)
e é a fonte de verdade para a reprodução do dataset — reexecutar o script é opcional.

---

# Instalação

Tempo total: aproximadamente **2 minutos**.

## Passo 1 — Obter o repositório

```bash
git clone https://github.com/brunanoroes/tradutor-dataset-phishing.git
cd tradutor-dataset-phishing
```

## Passo 2 — Criar o ambiente virtual

Linux/macOS:
```bash
python3 -m venv .venv
source .venv/bin/activate
```

Windows (PowerShell):
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

## Passo 3 — Instalar as dependências

```bash
pip install pandas openpyxl deep-translator
```

> Tempo esperado: 1–2 minutos. Espaço em disco: ≈ 80 MB.

## Passo 4 — Verificar a instalação e a conectividade

```bash
python -c "
import pandas, openpyxl
from deep_translator import GoogleTranslator
print('dependencias ok')
print('traducao:', GoogleTranslator(source='en', target='pt').translate('Your account has been suspended'))
"
```

Saída esperada:
```
dependencias ok
traducao: Sua conta foi suspensa
```

Se a segunda linha falhar, o serviço de tradução está indisponível ou bloqueado na sua
rede. Nesse caso, use o **Teste B** do teste mínimo, que não depende de rede.

Ao final deste passo, o ambiente está pronto.

---

# Teste mínimo

## Teste A — Tradução de uma amostra reduzida (≈ 1 minuto)

Este teste exercita a mesma lógica do script sobre 5 linhas, sem sobrescrever o arquivo
versionado:

```bash
python - <<'PY'
import pandas as pd
from deep_translator import GoogleTranslator

df = pd.read_excel("Pasta1.xlsx").head(5).copy()
tradutor = GoogleTranslator(source="auto", target="pt")

def traduzir(t):
    if pd.isna(t) or str(t).strip() == "":
        return t
    try:
        return tradutor.translate(str(t))
    except Exception as e:
        return f"Erro na tradução: {e}"

for i, orig in enumerate(df["Column2"], 1):
    print(f"\n--- {i} ---")
    print("EN:", str(orig)[:110])
    print("PT:", str(traduzir(orig))[:110])
PY
```

**Resultado esperado:** 5 pares de linhas, cada uma mostrando a mensagem original em inglês
e sua tradução em português. As traduções devem ser compreensíveis e preservar o sentido da
mensagem fraudulenta.

> Recursos: < 512 MB de RAM, ≈ 5 chamadas ao serviço de tradução, ≈ 1 minuto. Sem custo.

## Teste B — Verificar a saída versionada (≈ 30 segundos, sem rede)

Este teste **não acessa a internet** e verifica o produto efetivamente usado no trabalho:

```bash
python - <<'PY'
import pandas as pd

df = pd.read_csv("dataset_phishing_traduzido.csv", encoding="utf-8-sig")
print(f"Registros : {len(df)}")
print(f"Colunas   : {list(df.columns)}")

erros = df["Column2"].astype(str).str.startswith("Erro na tradução").sum()
print(f"Falhas de tradução registradas: {erros}")

print("\n--- 3 primeiras mensagens traduzidas ---")
for t in df["Column2"].head(3):
    print(" •", str(t)[:120])
PY
```

**Resultado esperado:** o arquivo carrega com **300 registros**, a coluna `Column2` contém
texto em português, e o número de falhas de tradução registradas é reportado (idealmente
zero ou próximo de zero).

## Teste C — Execução completa (opcional, ≈ 5 minutos)

```bash
python tradutor.py
```

**Resultado esperado:**
```
Lendo o arquivo Excel...
Iniciando a tradução de 300 linhas. Aguarde...
Sucesso! As linhas foram traduzidas e salvas em: dataset_phishing_traduzido.csv
```

> **Atenção:** este comando **sobrescreve** `dataset_phishing_traduzido.csv`. Como a
> tradução automática não é determinística, o novo arquivo pode diferir do versionado. Para
> restaurar: `git checkout dataset_phishing_traduzido.csv`.

## Solução de problemas

| Problema | Causa provável | Solução |
|---|---|---|
| `Erro: O arquivo 'Pasta1.xlsx' não foi encontrado` | Diretório errado | Execute a partir da raiz do repositório |
| `Erro: A coluna 'Column2' não foi encontrada` | Planilha alterada | Restaure o arquivo: `git checkout Pasta1.xlsx` |
| `Erro na tradução` em várias células | Limite de taxa da API do Google | Aguarde alguns minutos e repita; as falhas ficam visíveis na saída |
| `ModuleNotFoundError: openpyxl` | Engine de Excel ausente | `pip install openpyxl` |
| CSV com acentuação errada no Excel | Encoding | O script já grava em `utf-8-sig`; abra o arquivo diretamente, sem importação manual |
| Execução lenta | Uma chamada de rede por linha | Comportamento esperado: ≈ 1 segundo por mensagem |

---

# Experimentos

Este repositório **não sustenta uma reivindicação quantitativa própria**: ele documenta a
**procedência** de parte dos dados do artefato principal, tornando auditável a origem do
dataset — requisito de transparência metodológica, já que a qualidade do classificador
depende de como os dados foram obtidos.

As reivindicações do artigo são reproduzidas em:
**#1** [treinamento-BERTimbau](https://github.com/brunanoroes/treinamento-BERTimbau) ·
**#2** [Treinamento_TF-IDF-SVM](https://github.com/brunanoroes/Treinamento_TF-IDF-SVM) ·
**#3** [evolucao-prompt-RAG](https://github.com/brunanoroes/evolucao-prompt-RAG) ·
**#4** [VeritaPlugin](https://github.com/brunanoroes/VeritaPlugin) ·
**#5 e #6** [ConteudoExtraVeritaPlugin](https://github.com/brunanoroes/ConteudoExtraVeritaPlugin).

## Contribuição para o dataset BrScamsFacebook

| Item | Valor |
|---|---|
| Identificação da fonte | **Externo 2** |
| Base de origem | SMS Spam Collection (Kaggle / UCI) |
| Categoria alimentada | **Ataques de Phishing e Roubo de Dados** |
| Mensagens traduzidas | 300 |
| Produto | `dataset_phishing_traduzido.csv` |

A consolidação das seis fontes externas está documentada em
[ConteudoExtraVeritaPlugin](https://github.com/brunanoroes/ConteudoExtraVeritaPlugin),
arquivo `Datasets Externos/Golpes Datasets Externos.xlsx`. Das 300 mensagens traduzidas
aqui, um subconjunto foi selecionado na curadoria manual para compor as 75 instâncias da
categoria de phishing no dataset final de 450 instâncias.

## Reivindicações #1 e #2 — Procedência dos dados do BrScamsFacebook

As reivindicações #1 (F1-macro do BERTimbau) e #2 (comparação com o baseline) só são
interpretáveis se a origem dos dados de treinamento for auditável. Esta subseção descreve
como o revisor verifica a contribuição deste repositório para essa cadeia de procedência.

**Procedimento (≈ 5 minutos, sem custo):**

1. Execute o **Teste B** para confirmar o conteúdo da saída versionada
2. Abra `Pasta1.xlsx` e `dataset_phishing_traduzido.csv` lado a lado
3. Compare linhas correspondentes: a ordem é preservada pelo `head(300)`, de modo que a
   linha *n* do CSV corresponde à linha *n* da planilha de entrada

**Resultado esperado:** cada mensagem do CSV é a tradução para o português da mensagem
correspondente na planilha de entrada, com a ordem preservada.

**Recursos esperados:** leitor de planilhas. Tempo: ≈ 5 minutos. Custo: zero.

**Sobre o determinismo.** A tradução automática **não é determinística**: o serviço do
Google pode retornar formulações diferentes para o mesmo texto ao longo do tempo.
Reexecutar `tradutor.py` produzirá um arquivo semelhante, mas não necessariamente idêntico.
Por essa razão, a fonte de verdade para a reprodução do dataset é o
**`dataset_phishing_traduzido.csv` versionado**, e não uma nova execução do script. O que é
determinístico e verificável é a **correspondência linha a linha** entre entrada e saída.

---

# LICENSE

Este artefato é distribuído sob a **Licença MIT**. O texto completo está no arquivo
[LICENSE](LICENSE) deste repositório.

```
MIT License

Copyright (c) 2026 Bruna Norões

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions: [...]
```

A licença MIT cobre o **código do tradutor** e a organização dos dados derivados. O **SMS
Spam Collection** original permanece sujeito à licença de seus autores; este repositório
distribui apenas a amostra traduzida, para fins de pesquisa acadêmica, nas condições da
seção *Preocupações com segurança*.
