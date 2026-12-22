# PKL Web Demo

Aplikasi web Flask sederhana untuk simulasi alur DevSecOps PKL:
`GitHub -> Web Server (Docker) -> Scanner (Trivy / OWASP ZAP / Nmap / OpenVAS) -> DefectDojo`

## Menjalankan via Docker di Server
```bash
docker build -t pkl-web-demo .
docker run -d --name pkl-web-demo -p 3000:3000 pkl-web-demo
```

Akses di `http://IP_SERVER:3000`.
