# Acesso SSH à EC2 do n8n (Windows)

> **Status: resolvido em 05/12/2026.**
> Instância: `i-0fbed3bade58e0838` — IP `34.198.14.95` (Ubuntu 26.04).
> Usuário: `ubuntu`. Chave que funciona: `chave-coracao.pem` (1.704 bytes, ASCII).
> Domínio: `n8n-lucena.ddns.net` → `34.198.14.95` (Traefik em 443).

---

## 1. A chave que funciona e por que a original não abria

O `chave-coracao.pem` original estava salvo em **UTF-16 com BOM**
(início do arquivo: `FF FE 2D 00 2D 00 ...`). O SSH recusava com
`Load key ...: invalid format`.

O arquivo correto tem 1.704 bytes e começa com `-----BEGIN RSA PRIVATE KEY-----`.
O `haja-coracao.pem` (3.414 bytes) é o original em UTF-16 — **não use**.

### Converter o `.pem` para ASCII (PowerShell)

```powershell
cd C:\Users\Alexandre\Desktop\hajacoracao-infra\InfraAws

$content = Get-Content .\chave-coracao.pem -Raw
$content = $content.TrimEnd([char]0, "`r", "`n")
[System.IO.File]::WriteAllText("$PWD\chave-coracao.pem", $content, (New-Object System.Text.ASCIIEncoding))
```

Se der “acesso negado” ao gravar, o arquivo está com permissão trocada —
grave em outro nome (`chave-coracao-ascii.pem`) e use esse no SSH.

### Liberar o uso da chave

```powershell
icacls "C:\Users\Alexandre\Desktop\hajacoracao-infra\InfraAws\chave-coracao.pem" /inheritance:r /grant:r "$($env:USERNAME):(R,W)"
```

---

## 2. Conectar

```powershell
ssh -i "C:\Users\Alexandre\Desktop\hajacoracao-infra\InfraAws\chave-coracao.pem" ubuntu@34.198.14.95
```

Primeira conexão: digite `yes` para aceitar o fingerprint.

---

## 3. Conferir o n8n depois de entrar

```bash
sudo docker ps
sudo ls /opt/n8n
sudo cat /opt/n8n/.env | grep DOMAIN
cd /opt/n8n && sudo docker compose ps
```

O n8n roda atrás do Traefik em `https://n8n-lucena.ddns.net` (porta 443).
A porta 5678 **não** deve ficar aberta para a internet — o acesso é pelo
Traefik.

---

## 4. Se a instância travar de novo / perder o acesso (procedimento de rescisória)

O procedimento que funcionou: pegar o volume raiz, montar numa instância
auxiliar e corrigir o `authorized_keys` do usuário `ubuntu`.

1. **Console → EC2 → Instâncias** → selecione a n8n → **Actions → Instance state → Stop**.
2. Na instância desligada, em **Storages**, clique no volume raiz → **Actions → Detach volume**.
3. Lance uma instância auxiliar **Amazon Linux 2023**, na mesma região, com o key pair `chave-coracao`.
4. Na auxiliar, anexe o volume como `/dev/sdf` e aguarde `running`.
5. Monte a partição raiz (no Ubuntu é a primeira partição):

   ```bash
   sudo mkdir -p /mnt/recovery
   sudo mount /dev/xvdf1 /mnt/recovery
   sudo ls /mnt/recovery/home/ubuntu/.ssh/
   ```

6. Corrija o `authorized_keys` com a chave pública `chave-coracao`:

   ```bash
   sudo cp /mnt/recovery/home/ubuntu/.ssh/authorized_keys /mnt/recovery/home/ubuntu/.ssh/authorized_keys.bak
   sudo cp ~/.ssh/authorized_keys /mnt/recovery/home/ubuntu/.ssh/authorized_keys
   sudo chown 1000:1000 /mnt/recovery/home/ubuntu/.ssh/authorized_keys
   sudo chmod 600 /mnt/recovery/home/ubuntu/.ssh/authorized_keys
   sudo chown 1000:1000 /mnt/recovery/home/ubuntu/.ssh
   sudo chmod 700 /mnt/recovery/home/ubuntu/.ssh
   sudo umount /mnt/recovery
   ```

   (O UID 1000 é o padrão do `ubuntu` no Ubuntu. Se não for, use `id ubuntu`
   na instância correta.)

7. Detache o volume da auxiliar e anexe à n8n como **`/dev/sda1`** (root).
8. Start da instância n8n e entre com `ssh -i chave-coracao.pem ubuntu@34.198.14.95`.

> O volume raiz contém `/opt/n8n`, os containers e os volumes do Docker —
> nada é apagado nesse processo.

---

## 5. Security group (`sg-0e0d02cfd3cfd068b`)

Estado atual (05/12/2026):

| Porta | Faixa |
|---|---|
| 22 | acesso SSH (conferir no console) |
| 80, 443 | apenas `201.47.20.232/32` (IP de quem está usando) |
| 5678 | **revogado** (correto — n8n fica atrás do Traefik) |

Se a equipe precisar acessar o n8n, é preciso liberar as IPs dos membros
(no console: **Security groups → editar regras inbound**) ou usar um acesso
coletivo (VPN/bastão). Só liberar 5678 para `0.0.0.0/0` não é recomendado.

---

## 6. Segurança

- **Nunca** compartilhe o `.pem` nem comite no Git. O `.gitignore` já bloqueia
  `*.pem`.
- A chave `chave-coracao.pem` é local do seu usuário. Para o time, o ideal é
  um key pair próprio da automação — o `.pem` não vai para o commit.
- Se a chave vazar, regenerar o key pair e refazer o `authorized_keys`
  (seção 4).
