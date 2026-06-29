# LLM Code Analyzer

Ferramenta de análise de código Python usando IA (Groq + LLaMA 3.3).

## O que faz
Recebe um trecho de código Python e retorna uma análise completa com pontos positivos, possíveis bugs, sugestões de melhoria e nota de qualidade.

## Como usar

1. Clone o repositório
2. Instale as dependências:
   pip install groq
3. Crie um arquivo .env com sua chave:
   GROQ_API_KEY=sua_chave_aqui
4. Rode:
   python analyzer.py

## Stack
- Python
- Groq API
- LLaMA 3.3 70b