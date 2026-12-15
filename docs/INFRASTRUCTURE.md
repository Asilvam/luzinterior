# Infraestructura vigente

- Local: ~/Documents/Develop/luzinterior/poc-astro; original/ y backups/ privados fuera de Git.
- Astro ^7.4.14, TypeScript, pnpm 12.25.1, Node >=22.23.4 según package.json. Build: pnpm build; salida dist/.
- GitHub: https://github.com/Asilvam/luzinterior.git, main.
- Hosting: V2Networks, cPanel.
- POC: https://poc.luzinterior.org/, /home/luzinter/poc.luzinterior.org/.
- Original: /home/luzinter/public_html/ (no tocar).
- FTPS explícito: s500.v2nets.com:21; cuenta dedicada deploy-poc@luzinterior.org restringida a POC según configuración del propietario.
- Secrets: FTP_SERVER, FTP_USERNAME, FTP_PASSWORD. Nunca guardar contraseñas en Git.

[Publicación manual](DEPLOY-CPANEL.md) probada por el propietario. Workflow ../.github/workflows/deploy-poc.yml configurado para main, Node 24 y FTPS; bloqueado por facturación, transferencia no validada. No requiere Node permanente en cPanel. Código conserva robots.txt Disallow: / y meta noindex, nofollow; verificar en servidor tras publicar.
