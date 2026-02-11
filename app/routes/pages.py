from pathlib import Path

from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

from app.lib.content_loader import ContentLoader

BASE_DIR = Path(__file__).resolve().parent.parent
CONTENT_DIR = BASE_DIR.parent / "content"

router = APIRouter()
templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))
loader = ContentLoader(content_dir=CONTENT_DIR)


ENV_HEALTH = [
    {
        "name": "benchmarking",
        "status": "healthy",
        "sync": "synced",
        "release": "pr-latest",
        "note": "Chaos and resiliency validation",
    },
    {
        "name": "staging",
        "status": "healthy",
        "sync": "synced",
        "release": "v1.0.4",
        "note": "Pre-production verification",
    },
    {
        "name": "testnet",
        "status": "improving",
        "sync": "progressing",
        "release": "v1.0.4",
        "note": "Metadata tagging recently corrected",
    },
    {
        "name": "mainnet",
        "status": "healthy",
        "sync": "synced",
        "release": "v1.0.3",
        "note": "Production baseline stable",
    },
]

PIPELINE_EVENTS = [
    {
        "stage": "validate",
        "time": "09:10",
        "description": "PR checks complete with policy gates",
        "result": "pass",
    },
    {
        "stage": "build",
        "time": "09:14",
        "description": "Container image built and signed",
        "result": "pass",
    },
    {
        "stage": "promote",
        "time": "09:17",
        "description": "Kargo promotion to staging and testnet",
        "result": "pass",
    },
    {
        "stage": "observe",
        "time": "09:21",
        "description": "Latency and error budget checks",
        "result": "pass",
    },
]

HIGHLIGHTS = [
    {
        "icon": "rocket",
        "title": "Faster Delivery",
        "description": "Cut PR deployment time from ~17-27 minutes to ~2 minutes with smarter CI paths.",
    },
    {
        "icon": "shield-check",
        "title": "Reliability Engineering",
        "description": "Hardened Kubernetes services with NetworkPolicies, persistence controls, and anti-affinity.",
    },
    {
        "icon": "badge-dollar-sign",
        "title": "Cost Optimization",
        "description": "Drove 25% cloud cost reduction through right-sizing and automation at scale.",
    },
]

EXPERIENCE_CARDS = [
    {
        "company": "Radius",
        "role": "Platform / Infrastructure Engineering Co-op",
        "period": "Sep 2025 - Dec 2025",
        "icon": "settings-2",
        "impact": "~2 min deploy lead time",
        "summary": "Built and stabilized GitOps/Kubernetes delivery across benchmarking to mainnet with strong traceability and reliability controls.",
        "link": "/services",
    },
    {
        "company": "Societe Generale",
        "role": "Systems DevOps Engineer",
        "period": "Jul 2022 - Jul 2024",
        "icon": "building-2",
        "impact": "25% cloud cost reduction",
        "summary": "Automated 200+ migrations, improved provisioning speed from 2h to 25m, and rolled out observability across 150+ instances.",
        "link": "/deployments",
    },
]

TECH_STACK_GROUPS = [
    {
        "label": "Cloud & Infrastructure",
        "items": [
            {"name": "AWS", "src": "https://cdn.jsdelivr.net/gh/devicons/devicon/icons/amazonwebservices/amazonwebservices-original-wordmark.svg"},
            {"name": "GCP", "src": "https://cdn.jsdelivr.net/gh/devicons/devicon/icons/googlecloud/googlecloud-original.svg"},
            {"name": "Terraform", "src": "https://cdn.jsdelivr.net/gh/devicons/devicon/icons/terraform/terraform-original.svg"},
        ],
    },
    {
        "label": "Containers & GitOps",
        "items": [
            {"name": "Docker", "src": "https://cdn.jsdelivr.net/gh/devicons/devicon/icons/docker/docker-original.svg"},
            {"name": "Kubernetes", "src": "https://cdn.jsdelivr.net/gh/devicons/devicon/icons/kubernetes/kubernetes-plain.svg"},
            {"name": "GitHub Actions", "src": "https://cdn.jsdelivr.net/gh/devicons/devicon/icons/githubactions/githubactions-plain.svg"},
            {"name": "Git", "src": "https://cdn.jsdelivr.net/gh/devicons/devicon/icons/git/git-original.svg"},
        ],
    },
    {
        "label": "Observability",
        "items": [
            {"name": "Prometheus", "src": "https://cdn.jsdelivr.net/gh/devicons/devicon/icons/prometheus/prometheus-original.svg"},
            {"name": "Grafana", "src": "https://cdn.jsdelivr.net/gh/devicons/devicon/icons/grafana/grafana-original.svg"},
        ],
    },
    {
        "label": "Languages & Data",
        "items": [
            {"name": "Python", "src": "https://cdn.jsdelivr.net/gh/devicons/devicon/icons/python/python-original.svg"},
            {"name": "Go", "src": "https://cdn.jsdelivr.net/gh/devicons/devicon/icons/go/go-original.svg"},
            {"name": "Bash", "src": "https://cdn.jsdelivr.net/gh/devicons/devicon/icons/bash/bash-original.svg"},
            {"name": "JavaScript", "src": "https://cdn.jsdelivr.net/gh/devicons/devicon/icons/javascript/javascript-original.svg"},
            {"name": "PostgreSQL", "src": "https://cdn.jsdelivr.net/gh/devicons/devicon/icons/postgresql/postgresql-original.svg"},
            {"name": "MySQL", "src": "https://cdn.jsdelivr.net/gh/devicons/devicon/icons/mysql/mysql-original.svg"},
            {"name": "Redis", "src": "https://cdn.jsdelivr.net/gh/devicons/devicon/icons/redis/redis-original.svg"},
        ],
    },
]


def _base_context(request: Request) -> dict:
    profile = loader.load_profile()
    return {"request": request, "profile": profile}


@router.get("/", response_class=HTMLResponse)
def home(request: Request) -> HTMLResponse:
    context = _base_context(request)
    services = loader.load_collection("services")
    incidents = loader.load_collection("incidents")
    projects = loader.load_collection("projects")
    context.update(
        {
            "active_page": "home",
            "services": services,
            "incidents": incidents,
            "projects": projects,
            "env_health": ENV_HEALTH,
            "pipeline_events": PIPELINE_EVENTS,
            "highlights": HIGHLIGHTS,
            "experience_cards": EXPERIENCE_CARDS,
            "tech_stack_groups": TECH_STACK_GROUPS,
        }
    )
    return templates.TemplateResponse("home.html", context)


@router.get("/services", response_class=HTMLResponse)
def services(request: Request) -> HTMLResponse:
    context = _base_context(request)
    context.update(
        {
            "active_page": "services",
            "entries": loader.load_collection("services"),
        }
    )
    return templates.TemplateResponse("collection.html", context)


@router.get("/incidents", response_class=HTMLResponse)
def incidents(request: Request) -> HTMLResponse:
    context = _base_context(request)
    context.update(
        {
            "active_page": "incidents",
            "entries": loader.load_collection("incidents"),
        }
    )
    return templates.TemplateResponse("collection.html", context)


@router.get("/deployments", response_class=HTMLResponse)
def deployments(request: Request) -> HTMLResponse:
    context = _base_context(request)
    context.update(
        {
            "active_page": "deployments",
            "entries": loader.load_collection("deployments"),
        }
    )
    return templates.TemplateResponse("collection.html", context)


@router.get("/runbooks", response_class=HTMLResponse)
def runbooks(request: Request) -> HTMLResponse:
    context = _base_context(request)
    context.update(
        {
            "active_page": "runbooks",
            "entries": loader.load_collection("runbooks"),
        }
    )
    return templates.TemplateResponse("collection.html", context)


@router.get("/projects", response_class=HTMLResponse)
def projects(request: Request) -> HTMLResponse:
    context = _base_context(request)
    context.update(
        {
            "active_page": "projects",
            "entries": loader.load_collection("projects"),
        }
    )
    return templates.TemplateResponse("projects.html", context)


@router.get("/architecture", response_class=HTMLResponse)
def architecture(request: Request) -> HTMLResponse:
    context = _base_context(request)
    context.update(
        {
            "active_page": "architecture",
            "env_health": ENV_HEALTH,
            "mermaid_diagram": """
flowchart LR
    A[Developer Commit] --> B[GitHub Actions Validate]
    B --> C[Build + Sign Image]
    C --> D[Kargo Promotion]
    D --> E[Benchmarking]
    E --> F[Staging]
    F --> G[Testnet]
    G --> H[Mainnet]
    H --> I[ArgoCD Reconcile]
    I --> J[Telemetry and Incident Loop]
""",
        }
    )
    return templates.TemplateResponse("architecture.html", context)


@router.get("/about", response_class=HTMLResponse)
def about(request: Request) -> HTMLResponse:
    context = _base_context(request)
    context.update({"active_page": "about", "tech_stack_groups": TECH_STACK_GROUPS})
    return templates.TemplateResponse("about.html", context)
