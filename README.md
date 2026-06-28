# Coreano Descomplicado

Landing page do info-produto **+100 Mapas Mentais Visuais para aprender Coreano**.

Live em: **https://coreano-descomplicado.pages.dev**

Também serve de **template base** pros próximos sites de info-produto. Ver [`TEMPLATE_PATTERN.md`](./TEMPLATE_PATTERN.md) e [`BRIEF_NOVO_SITE.md`](./BRIEF_NOVO_SITE.md).

## Stack

- HTML/CSS/JS puro (zero framework)
- Carrosséis 100% CSS marquee (sem JS de carrossel)
- Deploy via Cloudflare Pages com `wrangler`
- Imagens otimizadas via Pillow (scripts em `/scripts`)

## Estrutura

```
.
├── index.html          # estrutura completa (14 seções)
├── styles.css          # paleta taegukgi (vermelho #CD2E3A + azul #0047A0 + branco)
├── app.js              # countdown 29:43 + CTA stubs
├── assets/             # mockups (PNG transparente) + screenshots + mapas mentais
├── scripts/            # pipeline de processamento de imagens
├── BRIEF_NOVO_SITE.md  # template do brief pra próximo nicho
└── TEMPLATE_PATTERN.md # documentação do esqueleto (pra reuso)
```

## Deploy

```powershell
wrangler pages deploy . --project-name coreano-descomplicado --branch main --commit-dirty=true
```

## Scripts auxiliares

Todos em Python (Pillow). Rodar de qualquer lugar.

| Script | Pra que serve |
|---|---|
| `scripts/remove_white_bg.py` | Tira fundo branco/claro de mockups via floodfill da quina + median cleanup |
| `scripts/remove_solid_bg_corner.py` | Variante: tira qualquer fundo sólido (navy, cinza, teal) baseado na cor da quina |
| `scripts/mask_gemini_watermark.py` | Cobre a ✦ do Gemini no canto inferior direito dos prints |
| `scripts/upscale_lanczos.py` | Reescala imagem ruim (ex: 256x447) com Lanczos 4x + unsharp mask |
| `scripts/compress_all.py` | Pipeline completo: resize + compressão de todos os PNGs/JPGs em `assets/` |

## Pendências

- [ ] Plugar checkout (Cakto provavelmente, 4 CTAs `data-plan` esperando link)
- [ ] Pixel UTMify
- [ ] Pixel Meta CAPI se rodar tráfego
