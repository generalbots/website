# Avisos de segurança — como cadastrar um incidente

A fonte canônica é **`security/advisories.json`**. O site é estático e não tem build,
então os demais formatos são espelhos editados à mão a partir dela.

## URLs públicas dos feeds

| Formato | URL |
| --- | --- |
| Índice canônico | `https://generalbots.org/security/advisories.json` |
| CSAF 2.0 (metadata do provedor) | `https://generalbots.org/security/csaf/provider-metadata.json` |
| CSAF 2.0 (índice de avisos) | `https://generalbots.org/security/csaf/index.json` |
| OSV | `https://generalbots.org/security/osv/index.json` |
| Atom/RSS | `https://generalbots.org/security/feed.xml` |
| Pacote offline | `https://generalbots.org/security/offline-bundle.json` |
| Página canônica | `https://generalbots.org/security/` |
| Contato / política | `https://generalbots.org/.well-known/security.txt` |

## Cadastro de um novo incidente

1. **Receber o relato em privado** — `security@pragmatismo.com.br`. Não publicar
   detalhes antes do embargo combinado (padrão: 90 dias).
2. **Validar e classificar** — confirmar versões afetadas, reprodutibilidade e
   impacto; definir severidade (CVSS), versão corrigida e data de publicação.
3. **Atribuir o identificador** — `GBSA-AAAA-NNNN` (ex.: `GBSA-2026-0001`).
4. **Adicionar o aviso ao índice canônico** em `security/advisories.json`, dentro
   de `advisories[]`:

   ```json
   {
     "id": "GBSA-2026-0001",
     "date": "2026-12-01",
     "title": "Título curto do aviso",
     "severity": "high",
     "cvss": "CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H",
     "affected": ["< 1.7.19"],
     "fixed": "1.7.20",
     "summary": "O que acontece e qual é o impacto.",
     "titleKey": "security.advisory.gbsa20260001.title",
     "references": []
   }
   ```

   Atualize também o campo `updated`. O `titleKey` é opcional: se existir nos
   arquivos `lang/*.json`, a homepage mostra o título traduzido; se não existir,
   usa o texto de `title`. O bloco de destaque da homepage lê este JSON
   automaticamente e mostra o aviso com a maior data — não é preciso editar
   `index.html` para publicar um aviso.
5. **Espelhar o aviso** nos formatos publicados:
   - `security/csaf/index.json` (e um arquivo `security/csaf/AAAA/GBSA-AAAA-NNNN.json`);
   - `security/osv/index.json` (e `security/osv/GBSA-AAAA-NNNN.json`);
   - `security/feed.xml` (nova entrada `<entry>` com `<id>`, `<updated>` e `<link>`);
   - `security/offline-bundle.json`.

   Em todos, atualize `updated`/`generated` para a data de publicação.
6. **Atualizar a página** `security/index.html`: trocar o estado "No active
   advisories" pelo aviso publicado e ajustar o rótulo "ATUALIZADO <ano>". Se
   aparecer texto novo, adicione a chave correspondente em `lang/*.json` nos
   dez idiomas (pt, en, es, fr, de, ja, zh-cn, it, ko, ru).
7. **Atualizar o site** — `VERSION.md` (patch para conteúdo; minor se for uma
   página nova) e, se o aviso criar um caminho público novo, `sitemap.xml` e a
   lista de verificação em `.github/workflows/deploy.yml`.
8. **Commit + push em `main`** — o workflow de deploy publica e faz o smoke test.

> Nota: `/.well-known/security.txt` vive no servidor e é preservado pelo deploy.
> Se a política de contato mudar, esse arquivo também precisa ser atualizado no
> servidor (fora do repositório).
