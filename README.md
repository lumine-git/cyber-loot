# Cyber Loot — Pipeline CI/CD com GitHub Actions e Docker

Aplicação web desenvolvida em **Django** com integração opcional ao **Firebase**, configurada com esteira completa de **Integração Contínua e Entrega Contínua (CI/CD)** utilizando **GitHub Actions** e **Docker Hub**.

---

## Arquitetura da Esteira (`.github/workflows/ci-cd.yml`)

A pipeline é acionada automaticamente a cada `push` na branch `main` ou manualmente via `workflow_dispatch`, sendo dividida em três estágios encadeados:

### 1. Qualidade (`qualidade`)
Garante a integridade do código antes de gerar qualquer artefato:
* **Verificação de Build:** Executa `python manage.py check` e `python manage.py collectstatic --noinput` para validar configurações e arquivos estáticos.
* **Auditoria de Segurança:** Executa `pip-audit` para identificar vulnerabilidades conhecidas nas dependências listadas em `requirements.txt`.
* **Análise Estática (Lint):** Executa `ruff check --select E9,F .` para detectar erros críticos de sintaxe, imports não utilizados e variáveis indefinidas.
* **Testes Unitários e Cobertura:** Executa a suíte de testes (`coverage run manage.py test tests`) sem depender de credenciais externas do Firebase, exigindo cobertura mínima de **50%** (`--fail-under=50`).

### 2. Build e Publicação (`build-and-push`)
Executado apenas quando o job `qualidade` é aprovado:
* Constrói a imagem Docker a partir do `Dockerfile` utilizando Buildx e cache do GitHub Actions.
* Realiza autenticação segura no **Docker Hub** via GitHub Secrets.
* Publica a imagem no repositório público **`luminedocker/cyber-loot`** com duas tags:
  * `latest` (versão mais recente da `main`)
  * `<sha>` (hash curto do commit para rastreabilidade)

### 3. Deploy em Produção (`deploy-producao`)
Estágio condicional (`vars.DEPLOY_ENABLED == 'true'`) que conecta via SSH ao servidor de destino, baixa a imagem atualizada (`latest`) do Docker Hub e reinicia o container em produção na porta `8000`.

---

## Secrets e Variáveis Configuradas no Repositório

| Tipo | Nome | Finalidade |
| :--- | :--- | :--- |
| **Secret** | `DOCKER_USERNAME` | Usuário da conta no Docker Hub (`luminedocker`) |
| **Secret** | `DOCKER_PASSWORD` | Token de acesso (PAT) do Docker Hub |
| **Secret** | `SSH_HOST` | Endereço do servidor de produção (opcional) |
| **Secret** | `SSH_USER` | Usuário SSH do servidor (opcional) |
| **Secret** | `SSH_KEY` | Chave privada SSH para deploy (opcional) |
| **Variable** | `IMG_NAME` | Nome da imagem no Docker Hub (`cyber-loot`) |
| **Variable** | `DEPLOY_ENABLED` | Habilita (`true`) ou desabilita (`false`) o deploy via SSH |

---

## Como Executar a Imagem Publicada

Com o Docker instalado, basta baixar e iniciar o container diretamente a partir do Docker Hub:

```bash
docker pull luminedocker/cyber-loot:latest
docker run -d --name cyber-loot -p 8000:8000 luminedocker/cyber-loot:latest
