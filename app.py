import os
from flask import Flask, render_template_string

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Noemi | Portafolio Dev</title>
    <style>
        :root {
            --bg: #f4fbf9;
            --ink: #16302a;
            --muted: #5f726d;
            --brand: #0f766e;
            --brand-dark: #115e59;
            --card: #ffffff;
            --line: #d7e7e3;
        }
        * { box-sizing: border-box; margin: 0; padding: 0; font-family: "Trebuchet MS", "Segoe UI", sans-serif; }
        body { background: var(--bg); color: var(--ink); line-height: 1.6; }
        nav {
            position: sticky; top: 0; z-index: 10;
            display: flex; justify-content: space-between; align-items: center;
            padding: 18px 8%; background: rgba(255,255,255,0.95);
            border-bottom: 1px solid var(--line); backdrop-filter: blur(6px);
        }
        .logo { font-size: 1.5rem; font-weight: 800; color: var(--brand); letter-spacing: 0.5px; }
        .logo span { color: var(--ink); }
        .nav-links a {
            color: var(--ink); text-decoration: none; margin-left: 22px; font-weight: 600; font-size: 0.95rem;
        }
        .nav-links a:hover { color: var(--brand); }
        .hero {
            padding: 90px 8%; display: grid; grid-template-columns: 1.2fr 0.8fr; gap: 40px; align-items: center;
            background: linear-gradient(140deg, #ecfdf5 0%, #dff7f1 45%, #f7fffd 100%);
        }
        .tag {
            display: inline-block; padding: 8px 14px; border-radius: 999px;
            background: #d9f3ee; color: var(--brand-dark); font-weight: 700; font-size: 0.85rem; margin-bottom: 18px;
        }
        h1 { font-size: 3.2rem; line-height: 1.1; margin-bottom: 20px; max-width: 760px; }
        h1 .accent { color: var(--brand); }
        .hero p { color: var(--muted); font-size: 1.1rem; max-width: 640px; margin-bottom: 28px; }
        .actions { display: flex; gap: 14px; flex-wrap: wrap; }
        .btn {
            display: inline-block; padding: 13px 24px; border-radius: 10px; text-decoration: none;
            font-weight: 700; transition: transform .2s, box-shadow .2s, background .2s;
        }
        .btn-primary { background: var(--brand); color: #fff; box-shadow: 0 8px 20px rgba(15,118,110,.18); }
        .btn-primary:hover { background: var(--brand-dark); transform: translateY(-2px); }
        .btn-secondary { background: #fff; color: var(--brand-dark); border: 1px solid #b9d9d3; }
        .btn-secondary:hover { transform: translateY(-2px); }
        .hero-card {
            background: var(--card); border: 1px solid var(--line); border-radius: 20px; padding: 32px;
            box-shadow: 0 10px 30px rgba(22,48,42,.06);
        }
        .hero-card .avatar {
            width: 88px; height: 88px; border-radius: 22px; background: linear-gradient(135deg, #0f766e, #34d399);
            color: white; display: flex; align-items: center; justify-content: center; font-size: 2rem; font-weight: 800; margin-bottom: 18px;
        }
        .hero-card h2 { font-size: 1.4rem; margin-bottom: 6px; }
        .hero-card p { color: var(--muted); margin-bottom: 16px; }
        .meta { list-style: none; }
        .meta li { padding: 10px 0; border-top: 1px solid #edf3f1; color: #29413b; font-size: 0.95rem; }
        .meta strong { color: var(--brand-dark); }
        section { padding: 78px 8%; }
        .section-head { margin-bottom: 36px; max-width: 680px; }
        .section-head h2 { font-size: 2.2rem; margin-bottom: 10px; }
        .section-head p { color: var(--muted); }
        .grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 24px; }
        .card {
            background: var(--card); border: 1px solid var(--line); border-radius: 16px; padding: 28px;
            box-shadow: 0 6px 18px rgba(22,48,42,.04);
        }
        .card .icon { font-size: 1.9rem; margin-bottom: 14px; }
        .card h3 { margin-bottom: 10px; font-size: 1.2rem; }
        .card p { color: var(--muted); font-size: 0.96rem; }
        .projects { background: #ffffff; border-top: 1px solid var(--line); border-bottom: 1px solid var(--line); }
        .project { border-left: 5px solid var(--brand); }
        .project .label {
            display: inline-block; font-size: 0.78rem; font-weight: 700; color: var(--brand-dark);
            background: #e8f7f4; padding: 5px 10px; border-radius: 999px; margin-bottom: 14px;
        }
        .about-wrap { display: grid; grid-template-columns: 1fr 1fr; gap: 28px; align-items: stretch; }
        .about-box { background: #16302a; color: #ecfdf5; border-radius: 18px; padding: 34px; }
        .about-box h2 { font-size: 2rem; margin-bottom: 14px; }
        .about-box p { color: #cfe7e1; margin-bottom: 14px; }
        .about-box a { color: #99f6e4; }
        .about-side { background: var(--card); border: 1px solid var(--line); border-radius: 18px; padding: 34px; }
        .about-side h3 { margin-bottom: 14px; font-size: 1.25rem; }
        .skills { display: flex; flex-wrap: wrap; gap: 10px; }
        .skill {
            padding: 9px 14px; background: #f0faf8; border: 1px solid #d6eae6; color: #1f4a42;
            border-radius: 999px; font-size: 0.9rem; font-weight: 600;
        }
        .contact { text-align: center; padding: 84px 8%; }
        .contact-box {
            max-width: 760px; margin: 0 auto; background: linear-gradient(135deg, #0f766e, #134e4a);
            color: white; padding: 44px 28px; border-radius: 22px; box-shadow: 0 16px 35px rgba(15,118,110,.22);
        }
        .contact-box h2 { font-size: 2.1rem; margin-bottom: 12px; }
        .contact-box p { color: #d7f3ee; margin-bottom: 24px; }
        .contact-box .btn-primary { background: #ecfeff; color: #134e4a; box-shadow: none; }
        .contact-box .btn-primary:hover { background: #ffffff; }
        footer {
            padding: 28px 8%; text-align: center; color: #56706a; font-size: 0.92rem;
            border-top: 1px solid var(--line); background: #fbfefd;
        }
        footer a { color: var(--brand-dark); text-decoration: none; font-weight: 700; }
        @media (max-width: 900px) {
            .hero, .about-wrap { grid-template-columns: 1fr; }
            .grid { grid-template-columns: 1fr; }
            h1 { font-size: 2.5rem; }
        }
        @media (max-width: 700px) {
            nav { flex-direction: column; gap: 14px; }
            .nav-links a { margin: 0 8px; }
            .hero { padding-top: 56px; }
        }
    </style>
</head>
<body>
    <nav>
        <div class="logo">Noemi<span>.dev</span></div>
        <div class="nav-links">
            <a href="#inicio">Inicio</a>
            <a href="#servicios">Servicios</a>
            <a href="#proyectos">Proyectos</a>
            <a href="#contacto">Contacto</a>
        </div>
    </nav>

    <header class="hero" id="inicio">
        <div>
            <div class="tag">Desarrollo web & automatización</div>
            <h1>Hola, soy <span class="accent">Noemi Soria</span> y creo soluciones digitales útiles.</h1>
            <p>
                Diseño y desarrollo aplicaciones web claras, funcionales y fáciles de mantener.
                Me enfoco en convertir ideas en productos digitales que aporten valor real.
            </p>
            <div class="actions">
                <a class="btn btn-primary" href="#proyectos">Ver proyectos</a>
                <a class="btn btn-secondary" href="https://github.com/mimisg130613" target="_blank" rel="noopener">Mi GitHub</a>
            </div>
        </div>
        <aside class="hero-card">
            <div class="avatar">NS</div>
            <h2>Noemi Soria</h2>
            <p>Estudiante y desarrolladora en formación, con interés en web, DevOps y buenas prácticas.</p>
            <ul class="meta">
                <li><strong>Usuario GitHub:</strong> mimisg130613-github</li>
                <li><strong>Enfoque:</strong> Aplicaciones web con Python</li>
                <li><strong>Objetivo:</strong> Aprender, construir y mejorar cada día</li>
            </ul>
        </aside>
    </header>

    <section id="servicios">
        <div class="section-head">
            <h2>Lo que puedo hacer</h2>
            <p>Servicios y habilidades orientadas a crear proyectos web simples, ordenados y funcionales.</p>
        </div>
        <div class="grid">
            <article class="card">
                <div class="icon">🧩</div>
                <h3>Desarrollo Web</h3>
                <p>Construcción de páginas y aplicaciones web con estructura clara, diseño responsive y enfoque práctico.</p>
            </article>
            <article class="card">
                <div class="icon">⚙️</div>
                <h3>Backend con Flask</h3>
                <p>Creación de aplicaciones en Python con Flask para prototipos, landing pages y servicios web ligeros.</p>
            </article>
            <article class="card">
                <div class="icon">🚀</div>
                <h3>CI/CD básico</h3>
                <p>Integración de flujos con GitHub Actions y Docker para automatizar construcción y despliegue.</p>
            </article>
        </div>
    </section>

    <section class="projects" id="proyectos">
        <div class="section-head">
            <h2>Proyectos destacados</h2>
            <p>Una muestra del tipo de trabajos que me gusta construir y documentar.</p>
        </div>
        <div class="grid">
            <article class="card project">
                <div class="label">Web App</div>
                <h3>Landing personal</h3>
                <p>Página de presentación desarrollada con Flask, con diseño limpio y secciones informativas.</p>
            </article>
            <article class="card project">
                <div class="label">DevOps</div>
                <h3>Pipeline CI/CD</h3>
                <p>Automatización de build y publicación de imagen Docker usando GitHub Actions y GHCR.</p>
            </article>
            <article class="card project">
                <div class="label">Práctica</div>
                <h3>Proyectos académicos</h3>
                <p>Ejercicios y aplicaciones creadas para fortalecer lógica, programación y trabajo con herramientas modernas.</p>
            </article>
        </div>
    </section>

    <section id="sobre-mi">
        <div class="about-wrap">
            <div class="about-box">
                <h2>Sobre mí</h2>
                <p>
                    Soy Noemi Soria, una entusiasta de la tecnología que disfruta aprender construyendo.
                    Este proyecto es una versión personalizada de una landing page con enfoque en práctica de CI/CD.
                </p>
                <p>
                    Puedes ver más de mi trabajo en
                    <a href="https://github.com/mimisg130613" target="_blank" rel="noopener">github.com/mimisg130613-github</a>.
                </p>
            </div>
            <div class="about-side">
                <h3>Tecnologías que uso</h3>
                <div class="skills">
                    <span class="skill">Python</span>
                    <span class="skill">Flask</span>
                    <span class="skill">HTML</span>
                    <span class="skill">CSS</span>
                    <span class="skill">Docker</span>
                    <span class="skill">GitHub Actions</span>
                    <span class="skill">Git</span>
                </div>
            </div>
        </div>
    </section>

    <section class="contact" id="contacto">
        <div class="contact-box">
            <h2>¿Hacemos algo juntos?</h2>
            <p>Estoy abierta a seguir aprendiendo, colaborar y crear nuevos proyectos.</p>
            <a class="btn btn-primary" href="https://github.com/mimisg130613" target="_blank" rel="noopener">Contactar por GitHub</a>
        </div>
    </section>

    <footer>
        <p>© 2026 Noemi Soria · Proyecto Flask + Docker + CI/CD</p>
        <p>GitHub: <a href="https://github.com/mimisg130613" target="_blank" rel="noopener">github.com/mimisg130613-github</a></p>
    </footer>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML)


@app.route("/salud")
def health():
    return {"status": "ok", "autor": "Noemi Soria"}


if __name__ == "__main__":
    debug_mode = os.environ.get("FLASK_DEBUG", "false").lower() == "true"
    app.run(host="0.0.0.0", port=5000, debug=debug_mode)