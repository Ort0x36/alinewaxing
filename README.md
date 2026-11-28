# Aline Waxing · landing (prévia)

Não edite `index.html` direto: ele é gerado.

- `python3 assets-src/build.py` gera `index.html`, `favicon.svg`, `logo.svg`, `robots.txt` e `sitemap.xml`.
  - Em `build.py` ficam `SITE` (domínio da Vercel), `OG_VER` e `PREVIEW` (noindex ligado na prévia).
- Logo em vetor em `assets-src/logo.py`:
  - "Aline" e "Waxing" em curvas da Sacramento (`assets-src/fontes-logo/`, licença OFL), engrossadas com contorno;
  - a flor de lótus e o laço, como no logo atual do Instagram.
- `python3 assets-src/make_og.py` gera `og-image.jpg`, a imagem do link no WhatsApp.
- `WHATSAPP_NUMBER` fica no começo do `<script>` de `assets-src/index.src.html`.
  - Está vazio na prévia.
  - Na versão final: `353874606187` (o 087 460 6187 das artes e da bio). Confirmar com a Aline.
- **Ideias principais:**
  - **Build your session:** mapa do corpo em SVG, com frente e costas, mais a lista de áreas.
    - Os serviços, preços e tempos do Booksy estão no objeto `SV`, e os combos do Booksy em `COMBOS`.
    - Quando a escolha é igual a um combo, aparece o nome, o preço e o tempo do combo.
    - Se a cliente marca coxa + meia perna, o site sugere trocar por perna inteira.
    - Os dias e os períodos seguem o horário do Booksy (`HOR`, fuso `Europe/Dublin`).
    - A mensagem do WhatsApp sai em EN ou PT (função `texto()`).
  - **Ditch the razor!:** controle deslizante que tira os espinhos do cacto (do post de 26/11/2026). As listas vêm dos posts do cacto e dos benefícios.
  - Faixa de Natal, só de 1/11 a 6/1, com a frase da arte de Natal dela.
  - Botão EN/PT. O site abre em inglês, ou em português se o navegador estiver em português. O `localStorage` lembra a escolha.
- **Fotos (`img/`):**
  - `aline.jpg`: foto real do post "Hi, I'm Aline" (junho de 2026), recortada acima do decote e sem o balão de texto;
  - `post-*.jpg`: artes do Instagram @alinewaxing, inteiras.
  - Nenhuma criança, nenhuma foto íntima, nenhum banco de imagem.
- Os preços foram copiados do Booksy em 28/11/2026. Quando ela mudar no Booksy, atualize `SV` e `COMBOS`.
