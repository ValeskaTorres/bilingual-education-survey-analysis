# Pesquisa sobre Educação Bilíngue: Limpeza e Análise Exploratória

**Português** · [English](README.en.md)

Limpar a exportação de uma pesquisa com escolas e classificar cada escola por um critério
público de carga horária em inglês.

> **Os dados deste repositório são sintéticos**, criados pelo script
> `src/generate_synthetic_data.py`. Os resultados reais citados abaixo são agregados e foram
> apresentados publicamente em evento do setor.

![Escolas por critério de carga horária](docs/criterion_published_pt.png)

## Problema

Pesquisas com escolas costumam ser exportadas em formato largo, com centenas de colunas,
envios duplicados, testes e respostas vazias. Antes de qualquer análise, é preciso limpar a base
e transformar as respostas sobre carga horária em uma classificação clara: a escola atende ou
não ao critério do setor?

## Dados

`data/synthetic/survey_export.csv`, criado por `src/generate_synthetic_data.py`, com os mesmos
tipos de problema de uma exportação real.

## Ferramentas

Python (pandas, matplotlib)

## Método

1. **Limpeza**: remove envios vazios, testes e duplicados (vale a resposta mais recente).
2. **Critério**: carga mínima em inglês por etapa, definida por uma associação do setor
   (Educação Infantil 75%, Fundamental 1 um terço, Fundamental 2 e Ensino Médio um quarto).
   Cada escola é classificada como "atende com folga", "atende no limite" ou "não atende".
3. **Leitura alternativa**: corte único de 50% da carga em inglês.
4. **Leitura ponderada**: resultado pesado pelo número de unidades de cada grupo, porque um
   grupo com várias unidades não vale o mesmo que uma escola sozinha.

## Resultados apresentados em evento do setor

| Indicador | Resultado |
|---|---|
| Escolas que atendem ao critério de carga horária | 65% |
| Escolas com 50% ou mais da carga em inglês | 63% |
| Exigem certificação dos professores: escolas com 50% ou mais da carga / demais | 76% / 47% |

## Como rodar

```bash
pip install -r requirements.txt
./run_analysis.sh
```

O resumo dos dados sintéticos fica em `results/synthetic_summary.md`.

## O que aprendi

Aprendi que uma exportação de pesquisa precisa ser tratada antes de virar resultado: remover testes, duplicados e respostas vazias muda a leitura final. Também aprendi a olhar o mesmo dado de mais de um jeito, com o critério oficial, com um corte alternativo e com o peso de cada grupo, e a explicar por que cada leitura existe. Transformar isso em um gráfico simples foi o que tornou o resultado fácil de comunicar.
