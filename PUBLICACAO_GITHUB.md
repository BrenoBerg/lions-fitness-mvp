# Publicação no GitHub

O ambiente que gerou este projeto não recebeu credenciais do GitHub. Para publicar no repositório já criado, use uma das opções abaixo sem compartilhar senha ou token.

## Opção recomendada: GitHub Desktop ou terminal

1. Clone o repositório existente:

   ```bash
   git clone https://github.com/BrenoBerg/lions-fitness-mvp.git
   cd lions-fitness-mvp
   git switch -c feat/mvp-tres-telas
   ```

2. Extraia o pacote entregue e copie todos os arquivos do projeto para a pasta clonada. Não copie uma pasta `.git` de outro projeto.
3. Confirme que `db.sqlite3` e `.env` não foram adicionados.
4. Versione e publique:

   ```bash
   git add .
   git commit -m "feat: implementa MVP funcional da Lions Fitness"
   git push -u origin feat/mvp-tres-telas
   ```

5. No GitHub, abra uma Pull Request de `feat/mvp-tres-telas` para `main`.
6. Aguarde o workflow **CI** concluir com sucesso e faça o merge.

## Opção pelo navegador

1. Abra `https://github.com/BrenoBerg/lions-fitness-mvp`.
2. Selecione **Add file > Upload files**.
3. Arraste o conteúdo do pacote, preservando a estrutura das pastas.
4. Selecione **Create a new branch for this commit and start a pull request**.
5. Use a branch como `feat/mvp-tres-telas` e a mensagem `feat: implementa MVP funcional da Lions Fitness`.
6. Crie a Pull Request, verifique a CI e conclua o merge.

## Verificação após publicar

Na aba **Actions**, o workflow deve executar:

- `python manage.py check`;
- verificação de migrações pendentes;
- os sete testes automatizados.

Nunca envie `db.sqlite3`, `.env`, senhas, tokens ou dados reais de alunos.
