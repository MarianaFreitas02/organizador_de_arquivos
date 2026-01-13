# 📂 Organizador de Arquivos em Python

> Um script de automação simples para organizar diretórios bagunçados (como a pasta de Downloads) agrupando arquivos por extensão.

![Python](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python)
![Status](https://img.shields.io/badge/Status-Funcional-green?style=for-the-badge)

## 🎯 Objetivo
Este projeto foi desenvolvido para automatizar a tarefa repetitiva de organizar arquivos. O script varre um diretório alvo, identifica as extensões dos arquivos e os move automaticamente para pastas categorizadas (ex: Imagens, Documentos, Executáveis).

## 🚀 Funcionalidades
- [x] Criação automática de pastas de destino se não existirem.
- [x] Mapeamento flexível de extensões (fácil de adicionar novos tipos).
- [x] Tratamento de arquivos que não se encaixam nas regras (move para "Outros" ou ignora).
- [x] Ignora pastas já existentes para evitar recursividade.

## 🛠️ Tecnologias Utilizadas
* **Python 3**
* Bibliotecas Nativas:
    * `os` (Manipulação do Sistema Operacional)
    * `shutil` (Operações de arquivo de alto nível)

## ⚙️ Como Configurar

1. **Clone o repositório:**
   ```bash
   git clone [https://github.com/SEU-USUARIO/organizador-arquivos-python.git](https://github.com/SEU-USUARIO/organizador-arquivos-python.git)