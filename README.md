## 1. LLM Selection & Prompt Engineering
### LLM Selection

Dalam project ini saya menggunakan **Gemini 2.5 Flash** sebagai Large Language Model (LLM).

Alasan pemilihan model ini:

- **Low latency** — Gemini 2.5 Flash memiliki response time yang cepat sehingga cocok untuk aplikasi AI agent yang membutuhkan respon hampir real-time.
- **Cost efficient** — Model ini lebih ringan dibandingkan model LLM besar lainnya sehingga cocok untuk prototype AI agent.
- **Structured output capability** — Gemini cukup stabil dalam menghasilkan output berbentuk JSON yang dapat langsung diproses oleh backend system.

LLM digunakan untuk melakukan reasoning terhadap struktur UI dan menghasilkan output yang sesuai dengan permintaan user.

---

### Prompt Engineering Strategy

Prompt dirancang agar AI Agent mampu menangani tiga jenis task utama:

1. **UI Element Detection**

Agent dapat menemukan elemen UI dari file JSON.

Contoh prompt: Find the login button

Output yang dihasilkan:

```json
{
  "element_found": true,
  "element": {
    "id": "login-button",
    "type": "submit",
    "value": "Login"
  }
}
```

## 2. MCP Server & Agentic Design
Pada project ini digunakan **Model Context Protocol (MCP) server sederhana** untuk memberikan akses terkontrol kepada AI agent terhadap data UI.

MCP server bertugas untuk:
- membaca file UI lokal (`login.json`)
- menyediakan struktur UI sebagai context untuk LLM
- membatasi akses langsung LLM terhadap filesystem

Tool utama yang digunakan oleh agent adalah: ui_files (login.json)
Tool ini membaca file UI JSON yang berisi daftar elemen antarmuka seperti tombol, input, dan label. Data tersebut kemudian diberikan sebagai context kepada LLM untuk dianalisis.

### Agentic Design

AI agent menggunakan pendekatan tool-augmented LLM, dimana LLM tidak hanya menghasilkan teks tetapi juga menggunakan tool untuk menyelesaikan task.

Alur kerja agent:
User Prompt,AI Agent menerima query,Agent membaca UI melalui MCP Server,LLM menganalisis struktur UI,Generate structured JSON response

Dengan pendekatan ini, agent dapat:
- menemukan elemen UI
- menghasilkan workflow langkah-langkah penggunaan UI
- membuat deskripsi komponen UI

Desain ini membuat sistem lebih modular dan extensible, sehingga tool tambahan atau sumber data UI lain dapat ditambahkan di masa depan.
## 3. Evaluation & Performance

### Functional Evaluation

Sistem diuji menggunakan beberapa jenis prompt untuk memastikan AI agent dapat menangani berbagai task yang diharapkan.

| Prompt | Expected Result |
|------|------|
| Find the login button | menemukan elemen UI dari JSON |
| How do I reset my password | menghasilkan workflow 7 langkah |

Dari pengujian tersebut, agent berhasil menghasilkan **structured JSON output** yang dapat langsung diproses oleh frontend.

---

### Response Performance

Dengan menggunakan **Gemini 2.5 Flash**, rata-rata waktu respon sistem berada di kisaran:
~1–2 detik per request

Hal ini cukup cepat untuk aplikasi UI assistant berbasis AI yang membutuhkan interaksi hampir real-time.

---

### Robustness

Untuk menjaga stabilitas sistem, backend melakukan beberapa langkah penanganan response:

- membersihkan formatting markdown dari response LLM
- mem-parse output menggunakan `json.loads()`
- menyediakan fallback jika parsing gagal

Dengan pendekatan ini, sistem tetap dapat menampilkan output walaupun format JSON dari LLM tidak sempurna.