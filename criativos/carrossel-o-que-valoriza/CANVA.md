# Carrossel "O que faz uma casa valer mais"

5 slides de 1080 × 1350 px (retrato 4:5 do Instagram), prontos para publicar.
O layout segue a referência editorial: título com número, uma linha curta, texto direto e uma foto grande ao lado.

## Identidade

| Uso | Cor | Hex |
| --- | --- | --- |
| Títulos, barras e faixas escuras | Azul Idear | `#20344E` |
| Números, quadrado e linhas finas | Bronze Idear | `#716B4C` |
| Detalhes sobre o azul | Dourado de apoio | `#B7A968` |
| Fundo | Marfim | `#FAF8F4` |
| Textos de apoio | Pedra | `#5B6570` |

- Títulos: **Cormorant Garamond** (regular). Textos: **Sora** (light). As duas existem no Canva.
- Todo render leva o selo "Imagem ilustrativa".

## Slides

| Slide | Layout | Título | Texto | Foto |
| --- | --- | --- | --- | --- |
| 1 | Moldura de linha fina com quadrado no canto, texto à esquerda, logo centralizado embaixo, foto alta à direita e bloco azul sob a foto | O que faz uma casa valer mais | Três pontos que sustentam o valor de um imóvel ao longo do tempo. | `piscina` |
| 2 | Barra azul vertical à esquerda, número em bronze, foto à direita com o canto superior esquerdo cortado | 1. Localização e entorno | Condomínio fechado cercado de mata, portaria 24 horas e a 15 minutos do centro de Itatiba. | `fachada-perspectiva` |
| 3 | Foto à esquerda com o canto inferior direito cortado, número grande, ponto dourado e faixa azul no rodapé com o símbolo | 2. Qualidade dos acabamentos | Pedra natural, madeira com luz embutida e granilite do piso ao teto. Materiais que não saem de moda. | `jantar` |
| 4 | Igual ao 2, espelhado: foto à esquerda e barra azul à direita | 3. Diferenciais raros | Pé-direito alto, espaço gourmet com piscina e prainha, 40 m² livres e quatro vagas. | `gourmet-mesa` |
| 5 | Igual ao 1, em fundo azul com detalhes dourados | Conheça a casa | 240 m², 3 suítes e 4 vagas no Ecologie Residencial, em Itatiba. Agende sua visita: (11) 98389-5608, WhatsApp. | `closet` |

## Filtro nas fotos

As fotos de `fotos-com-filtro/` já estão tratadas e podem ir direto para o Canva. O tratamento tem:
- mais contraste;
- tom quente, com realces dourados;
- uma luz suave de fim de tarde nas fachadas;
- saturação um pouco maior;
- vinheta leve e nitidez.

Para tratar outra foto da casa do mesmo jeito, rode o `filtro.py` (use 0.35 no final para fachadas):

```bash
python3 criativos/carrossel-o-que-valoriza/fotos-com-filtro/filtro.py public/images/casa/suite-principal.webp saida.jpg
```

No Canva, um efeito parecido sai em "Editar foto" > "Ajustar": temperatura +15, contraste +15, realces -10, sombras -10, saturação +10 e vinheta 15.

## Como levar para o Canva

**Mais rápido:** crie um "Post do Instagram (retrato) 1080 × 1350" com 5 páginas e coloque um JPG desta pasta em cada página.

**Editável:** envie as fotos de `fotos-com-filtro/` e os logos de `public/brand/`, depois monte cada slide pela tabela acima. Para gerar uma base no Canva IA, use este prompt:

> Crie um carrossel de Instagram com 5 slides de 1080 × 1350 em estilo editorial de imobiliária de alto padrão. Fundo marfim #FAF8F4, títulos em Cormorant Garamond no azul #20344E com número do tópico em bronze #716B4C, uma linha curta embaixo do título e um texto de no máximo 20 palavras em Sora cinza #5B6570. Cada slide tem uma foto alta ocupando a metade da largura, às vezes com um canto cortado na diagonal, linhas finas em bronze formando moldura e rodapé "IDEAR | UMA CASA POR VEZ". Use barras verticais e faixas de rodapé em azul #20344E. O último slide tem fundo azul com detalhes em dourado #B7A968.

## Legenda sugerida

O que faz uma casa valer mais com o tempo? Localização, acabamentos que não saem de moda e diferenciais difíceis de encontrar. A casa à venda no Ecologie Residencial, em Itatiba, reúne os três.

Agende sua visita pelo WhatsApp (11) 98389-5608 ou pelo link na bio.

Imagens ilustrativas. Móveis e decoração são sugestões de ambientação e não acompanham o imóvel.

#Itatiba #CasaAVenda #AltoPadrao #EcologieResidencial #IdearEmpreendimentos
