# Bancada didática – manipulador planar flexível

Rotinas em Arduino e em Python do Trabalho de Conclusão de Curso **"Análise experimental de um manipulador planar flexível: estrutura, sensoriamento e compensação de comando"** (Engenharia Mecânica, DEMEC/UFPE, 2026).

**Autor:** Carlos José
**Orientador:** Prof. Dr. Guaraci Guimarães Bastos Júnior
**Coorientador:** Me. Adson Beserra da Silva

Cada rotina corresponde a um apêndice do trabalho, que descreve o ambiente, as entradas e as figuras que ela gera.

## Conteúdo

| Pasta e arquivo | Apêndice | Função |
|---|---|---|
| `arduino/ensaio1_varredura/ensaio1_varredura.ino` | B | Ensaio 1: um servo motor em 90° e o outro de 0° a 180°, em passos configuráveis |
| `arduino/ensaio2_combinacoes/ensaio2_combinacoes.ino` | C | Ensaio 2: as 25 combinações de 0°, 45°, 90°, 135° e 180° nos dois servo motores |
| `arduino/ensaio3_largura_pulso/ensaio3_largura_pulso.ino` | D | Ensaio 3: caracterização por largura de pulso, comandada pelo monitor serial |
| `python/malha_1_tensao_von_mises.py` | F (rotina 1) | Tendência da tensão de Von Mises com o refino da malha |
| `python/malha_2_deformacao_total.py` | F (rotina 2) | Tendência da deformação total no extremo livre |
| `python/malha_3_gravidade_engrenagens.py` | F (rotina 3) | Tensão nas engrenagens com e sem gravidade |
| `python/ensaio1_trajetorias.py` | G | Ensaio 1: ângulo da junta, curva desejada, sobressinal e tempo de acomodação |
| `python/ensaio2_mapa_angular.py` | H | Ensaio 2: mapa angular, cinemática direta e erro de posição |
| `python/ensaio3_funcao_comando.py` | I | Ensaio 3: estatísticas das marcações, função de comando de cada unidade e comparação entre o braço de fábrica e o extensor novo |

## Como usar

**Arduino.** Abra o arquivo `.ino` no ambiente de programação do Arduino (a pasta tem o mesmo nome do arquivo, como o ambiente exige), selecione a placa Arduino UNO e carregue a rotina. As rotinas usam a biblioteca `Servo`, que acompanha o ambiente. Nas rotinas comandadas pelo monitor serial, use a taxa de 9600 baud.

**Python.** As rotinas foram escritas para o Google Colab. Crie um caderno, cole o arquivo inteiro em uma célula e execute. Cada rotina é independente das demais. As que leem dados do Google Drive trazem, no início, as pastas e os nomes das planilhas, que devem ser ajustados à conta de quem executa. As rotinas dos ensaios 2 e 3 e as de malha já trazem os dados no próprio código.

## Como citar

JOSÉ, C. **BancadaDidatica_Carlos**: rotinas em Arduino e em Python da bancada didática do manipulador planar flexível. [S. l.]: GitHub, 2026. Disponível em: https://github.com/carlosjljr/BancadaDidatica_Carlos.

O arquivo de citação, `CITATION.cff`, traz os mesmos dados no formato lido pelo botão **Citar este repositório**. Os nomes deste arquivo de apresentação (`README.md`) e do arquivo de citação são fixos, pois é por eles que o GitHub os reconhece.
