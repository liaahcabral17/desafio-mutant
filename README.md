# Desafio de automação QA | Sauce Demo

Automação de quatro cenários no [Sauce Demo](https://www.saucedemo.com/) com Robot Framework e Python. Os casos ficam em uma suíte Robot e chamam palavras-chave implementadas em Python com Playwright. Cada cenário abre e encerra sua própria sessão de navegador. A sessão limita as requisições ao domínio testado para que os fluxos rodem sem serviços externos, como fontes e telemetria.

| Cenário | Resultado esperado |
| --- | --- |
| Login com sucesso | Redireciona para o inventário e exibe o título Products e a lista de produtos. |
| Login inválido | Exibe a mensagem de credenciais inválidas. |
| Adição ao carrinho | Exibe o Sauce Labs Backpack na lista de itens do carrinho. |
| Logout | Retorna à URL inicial e exibe o formulário de login. |

## Instalação

Pré-requisitos: Python 3.10 ou superior e acesso à internet. Na raiz do projeto, crie um ambiente virtual.

```bash
python -m venv .venv
```

Ative o ambiente com `.\.venv\Scripts\Activate.ps1` no PowerShell ou `source .venv/bin/activate` no macOS/Linux. Depois, instale as dependências e o Chromium.

```bash
python -m pip install -r requirements.txt
python -m playwright install chromium
```

Em Linux, se o Chromium indicar bibliotecas do sistema ausentes, use `python -m playwright install --with-deps chromium`.

## Execução

```bash
python -m robot --outputdir results tests/
```

Para acompanhar a execução com a janela do navegador aberta:

```bash
python -m robot --variable HEADLESS:False --outputdir results tests/
```

Abra `results/report.html` para conferir o resumo ou `results/log.html` para ver o passo a passo. O Robot também gera `results/output.xml`.

## Estrutura

| Caminho | Conteúdo |
| --- | --- |
| `tests/saucedemo.robot` | Quatro cenários, dados de teste e configuração de abertura e fechamento do navegador. |
| `libraries/SauceDemo.py` | Palavras-chave de navegação, interação e validação com Playwright. |
| `requirements.txt` | Versões das dependências. |
| `evidencias/` | Relatório, log e XML de uma execução contra o Sauce Demo. |

## Evidência de execução

Em 29/11/2026, os quatro cenários passaram no Chromium contra o site público. Consulte [o relatório](evidencias/report.html) ou [o log detalhado](evidencias/log.html). Se estiver no GitHub, baixe os dois HTMLs para a mesma pasta e abra o relatório no navegador.
