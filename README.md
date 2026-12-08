# render-blender

Renderiza animações Blender (`.py`) no GitHub Actions, dividindo os quadros em vários jobs em paralelo.
Repositório público = Actions grátis.

## Como rodar
Actions → `render-blender` → Run workflow. Os padrões rodam um teste (`teste-cubo.py`, 60 quadros, 4 jobs, motor Workbench).

Campos: `script` (seu .py na raiz do repositório), `inicio`/`fim` (quadros), `jobs` (até 20), `motor`,
`largura`/`altura`, `fps`, `amostras`, `folha_a_cada` (1 quadro a cada N vira folha de contato), `blender_url` (opcional).

## O que sai
Uma Release `render-N` com `video.mp4` (sem áudio) e `folha_001.png`... (folhas de contato, 6 quadros cada, 1080x1280).
Os links aparecem no resumo do job e são públicos, então a IA revisora pode abrir as folhas.

## Arquivos
- `.github/workflows/render-blender.yml`: o fluxo (plano → render em paralelo → montar → publicar).
- `plano.py`: divide os quadros em blocos.
- `ajustes.py`: roda depois do seu script e aplica motor, tamanho, fps e amostras.
- `teste-cubo.py`: cena mínima para validar o fluxo.

Seu script `.py` deve montar a cena inteira (objetos, câmera, luz, animação) e não precisa salvar nem renderizar.
