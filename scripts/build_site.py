#!/usr/bin/env python3
"""Generate the Axiom Zeta Research static website.

The generated HTML is committed so Vercel can serve the repository without a
build step. Run this script after editing the structured research content.
"""

from __future__ import annotations

import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = "https://axiomzeta-innovations.com"
CORPORATE = "https://axiomzetainnovations.com"
UPDATED = "2026-12-13"

NAV = [
    ("Research Overview", "/research/"),
    ("Mathematics & Computational Science", "/mathematics/"),
    ("Artificial Intelligence", "/artificial-intelligence/"),
    ("Memory & Information Science", "/memory-information/"),
    ("Physics & Advanced Engineering", "/physics-engineering/"),
    ("Experimental Laboratory", "/laboratory/"),
    ("Publications", "/publications/"),
    ("Research Repositories", "/repositories/"),
    ("Validation & Collaboration", "/validation-collaboration/"),
]

MATURITY = {
    "theoretical": "Theoretical Framework",
    "implementation": "Computational Implementation",
    "prototype": "Experimental Prototype",
    "benchmarked": "Internally Benchmarked",
    "reproduced": "Independently Reproduced",
    "physical": "Physically Validated",
}


def esc(value: object) -> str:
    return html.escape(str(value), quote=True)


def badge(text: str, tone: str = "") -> str:
    return f'<span class="badge {esc(tone)}">{esc(text)}</span>'


def maturity_badge(key: str) -> str:
    tone = {
        "theoretical": "rose",
        "implementation": "",
        "prototype": "amber",
        "benchmarked": "emerald",
        "reproduced": "emerald",
        "physical": "emerald",
    }[key]
    return badge(MATURITY[key], tone)


def card(title: str, body: str, *, index: str = "", href: str = "", link_text: str = "Explore", badges: list[str] | None = None) -> str:
    badge_html = f'<div class="badge-row">{"".join(badges)}</div>' if badges else ""
    link = f'<a class="card-link" href="{esc(href)}">{esc(link_text)} <span aria-hidden="true">→</span></a>' if href else ""
    index_html = f'<div class="card-index">{esc(index)}</div>' if index else ""
    return f"""
      <article class="card">
        {index_html}
        <h3>{esc(title)}</h3>
        {badge_html}
        <p>{body}</p>
        {link}
      </article>
    """


def section_head(kicker: str, title: str, body: str = "") -> str:
    body_html = f"<p>{body}</p>" if body else ""
    return f"""
      <div class="section-head">
        <p class="kicker">{esc(kicker)}</p>
        <h2>{esc(title)}</h2>
        {body_html}
      </div>
    """


def layout(*, title: str, description: str, path: str, body: str, current: str = "", schema_type: str = "WebPage") -> str:
    nav_html = []
    for label, href in NAV:
        current_attr = ' aria-current="page"' if href == current else ""
        nav_html.append(f'<a href="{href}"{current_attr}>{esc(label)}</a>')
    canonical = BASE + path
    schema = {
        "@context": "https://schema.org",
        "@type": schema_type,
        "name": title,
        "description": description,
        "url": canonical,
        "isPartOf": {
            "@type": "WebSite",
            "name": "Axiom Zeta Research",
            "url": BASE + "/",
        },
        "publisher": {
            "@type": "Organization",
            "name": "Axiom Zeta Innovations LLC",
            "url": CORPORATE + "/",
        },
        "dateModified": UPDATED,
    }
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{esc(title)} | Axiom Zeta Research</title>
  <meta name="description" content="{esc(description)}">
  <meta name="robots" content="index,follow">
  <meta name="theme-color" content="#05080d">
  <link rel="canonical" href="{esc(canonical)}">
  <link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Ccircle cx='32' cy='32' r='29' fill='%2307111f' stroke='%2343e6b0'/%3E%3Ctext x='32' y='43' text-anchor='middle' font-family='Georgia' font-size='34' fill='%2343e6b0'%3E%CE%B6%3C/text%3E%3C/svg%3E">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="Axiom Zeta Research">
  <meta property="og:title" content="{esc(title)} | Axiom Zeta Research">
  <meta property="og:description" content="{esc(description)}">
  <meta property="og:url" content="{esc(canonical)}">
  <meta name="twitter:card" content="summary">
  <link rel="stylesheet" href="/assets/site.css">
  <script type="application/ld+json">{json.dumps(schema, ensure_ascii=False)}</script>
</head>
<body>
  <a class="skip-link" href="#main">Skip to main content</a>
  <div class="utility-bar">
    <div class="wrap utility-inner">
      <span>Axiom Zeta Research · Scientific portal</span>
      <span class="domain-pair">
        <a href="{CORPORATE}/">Corporate website</a>
        <a href="/validation-collaboration/">Independent validation</a>
      </span>
    </div>
  </div>
  <header class="site-header">
    <div class="wrap header-inner">
      <a class="brand" href="/" aria-label="Axiom Zeta Research home">
        <span class="brand-mark" aria-hidden="true">ζ</span>
        <span class="brand-text"><strong>Axiom Zeta Research</strong><span>Explore · Formalize · Engineer · Validate</span></span>
      </a>
      <button class="menu-button" type="button" aria-expanded="false" aria-controls="main-nav">Menu</button>
      <nav class="main-nav" id="main-nav" aria-label="Research navigation">
        {''.join(nav_html)}
      </nav>
    </div>
  </header>
  <main id="main">
{body}
  </main>
  <footer class="footer">
    <div class="wrap">
      <div class="footer-grid">
        <div>
          <h3>Axiom Zeta Research</h3>
          <p>The scientific research and experimental engineering portal of Axiom Zeta Innovations LLC. Discovery is not dependent upon institutional permission. Scientific credibility is earned through evidence.</p>
        </div>
        <div>
          <h3>Research</h3>
          <ul>
            <li><a href="/mathematics/">Mathematics &amp; Computational Science</a></li>
            <li><a href="/artificial-intelligence/">Artificial Intelligence</a></li>
            <li><a href="/memory-information/">Memory &amp; Information Science</a></li>
            <li><a href="/physics-engineering/">Physics &amp; Advanced Engineering</a></li>
          </ul>
        </div>
        <div>
          <h3>Evidence</h3>
          <ul>
            <li><a href="/laboratory/">Experimental Laboratory</a></li>
            <li><a href="/publications/">Publications</a></li>
            <li><a href="/repositories/">Research Repositories</a></li>
            <li><a href="/validation-collaboration/">Validation &amp; Collaboration</a></li>
          </ul>
        </div>
        <div>
          <h3>Two domains, one organization</h3>
          <p><a href="{CORPORATE}/">axiomzetainnovations.com</a> carries corporate identity, flagship technologies, commercial opportunities, intellectual property, licensing, investment, and enterprise solutions.</p>
          <p><a href="/">axiomzeta-innovations.com</a> carries scientific foundations, frameworks, experimental engineering, publications, and validation.</p>
        </div>
      </div>
      <div class="footer-bottom">
        <span>© 2026 Axiom Zeta Innovations LLC</span>
        <span>Research status reviewed {UPDATED} · Claims are maturity-classified</span>
      </div>
    </div>
  </footer>
  <script src="/assets/site.js" defer></script>
</body>
</html>
"""


def page_hero(kicker: str, title: str, lede: str, *, breadcrumb: str = "Research", badges: list[str] | None = None) -> str:
    badge_html = f'<div class="badge-row">{"".join(badges)}</div>' if badges else ""
    return f"""
    <section class="page-hero">
      <div class="wrap">
        <div class="breadcrumb"><a href="/">Axiom Zeta Research</a> / {esc(breadcrumb)}</div>
        <p class="eyebrow">{esc(kicker)}</p>
        <h1>{esc(title)}</h1>
        <p class="hero-lede">{lede}</p>
        {badge_html}
      </div>
    </section>
    """


def write_page(path: str, content: str) -> None:
    target = ROOT / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content, encoding="utf-8")


FRAMEWORKS = [
    {
        "slug": "hrm",
        "name": "Helical Recursive Manifold",
        "short": "HRM",
        "maturity": "implementation",
        "summary": "A recursive state-space framework in which interacting mechanisms evolve, contest, and consolidate structured states rather than merely passing a single representation forward.",
        "foundations": [
            "State is treated as a structured, revisable object with provenance, confidence, constraints, and history—not only as a vector of activations.",
            "Recursion is used to revisit prior commitments under new evidence. Helical structure expresses the idea that a system can return to a related state at a different level of organization rather than simply repeating itself.",
            "Disagreement is preserved as information. Competing mechanisms may propose incompatible transitions, and the arbitration record becomes part of the scientific object.",
        ],
        "objectives": [
            "Formalize recursive state transitions, invariants, convergence conditions, and failure modes.",
            "Connect manifold geometry with symbolic constraints, memory, arbitration, and replayable computation.",
            "Determine when recursive organization produces measurable advantages over feed-forward, recurrent, and conventional agent architectures.",
        ],
        "implementations": [
            "The Thoth workbenches implement a propose–arbitrate–commit–ledger–replay cycle across market, AI-ecosystem, and severe-weather research instruments.",
            "Triunity Intelligence applies related principles to governed multi-tool systems with evidence provenance and confirmation-gated action.",
            "Formal manuscripts and simulation code explore the mathematical structure independently of any single application.",
        ],
        "applications": ["Adaptive intelligence", "Forecasting research", "Digital twins", "Scientific simulation", "Governed multi-agent systems"],
        "evidence": "Working computational implementations and auditable runtime loops exist. Predictive superiority has not been established; several historical benchmark displays were identified as placeholders and are explicitly excluded from the evidence record.",
        "questions": [
            "Which HRM invariants survive changes in scale, domain, and mechanism population?",
            "Can arbitration quality be measured independently of downstream task performance?",
            "What formal conditions distinguish productive recursion from oscillation or self-confirmation?",
        ],
    },
    {
        "slug": "hrmit",
        "name": "Helical Recursive Manifold Intelligence Technology",
        "short": "HRMIT",
        "maturity": "prototype",
        "summary": "An intelligence architecture integrating recursive manifolds, adaptive state dynamics, memory, arbitration, resource awareness, and local-first computation. Topology is one dimension, not the whole system.",
        "foundations": [
            "HRMIT joins geometric state organization with learning dynamics, persistent memory, mechanism arbitration, and explicit computational budgets.",
            "The architecture is intended to make intelligence inspectable at the level of state transitions and commitments, rather than treating every internal decision as inaccessible.",
            "Sovereign and local-first operation are architectural requirements: the system should remain useful without surrendering its memory or reasoning process to a remote provider.",
        ],
        "objectives": [
            "Build independently trainable models whose mechanisms must earn promotion against conventional controls.",
            "Measure whether recursive field dynamics improve learning, memory, calibration, or resource efficiency.",
            "Develop evaluation gates that separate mechanics tests from capability claims.",
        ],
        "implementations": [
            "AZ-LLM includes a conventional Transformer scientific control, bounded training runs, inference services, memory research, and experimental HRMIT field-dynamics paths.",
            "EVIE research explores larger field-residual configurations and neuromorphic edge variants.",
            "Gate-based development records what has passed, what remains disabled, and what has not yet been measured.",
        ],
        "applications": ["Sovereign language models", "Adaptive agents", "Edge intelligence", "Scientific assistants", "Resource-aware inference"],
        "evidence": "A 10.7-million-parameter Transformer control and bounded CPU training have been implemented and evaluated. Early generated samples were word-like rather than coherent, and no general intelligence or superiority claim is made. A defined 2.49-billion-parameter EVIE configuration has passed mechanics tests but has not undergone full training.",
        "questions": [
            "Do HRMIT field residuals improve held-out loss or downstream behavior at matched compute?",
            "Which memory and arbitration mechanisms remain useful as model scale increases?",
            "Can local-first systems maintain capability without unacceptable latency, energy, or storage costs?",
        ],
    },
    {
        "slug": "hieromathematics",
        "name": "Hieromathematics & Hierocoding",
        "short": "Hieromathematics",
        "maturity": "theoretical",
        "summary": "A mathematical and computational program for structured relationships, contextual meaning, semantic organization, and transformations across levels of representation.",
        "foundations": [
            "Hieromathematics studies how entities, relations, contexts, and constraints retain identity while moving between levels of abstraction.",
            "Hierocoding concerns representations that preserve relational structure during encoding, compression, retrieval, and reconstruction.",
            "Hierarchy is not treated as a simple tree. Cross-level links, contextual roles, exceptions, and recursive references are central to the framework.",
        ],
        "objectives": [
            "Define operators for relation-preserving transformation and context-sensitive composition.",
            "Connect semantic structure with compression, memory addressing, and machine reasoning.",
            "Identify invariants that allow a representation to be reduced without losing the relationships that make it meaningful.",
        ],
        "implementations": [
            "Concepts inform BRMO research, adaptive memory organization, and experimental neural architectures.",
            "Formalization remains active; implementation claims are limited to the specific systems that encode and test particular operators.",
        ],
        "applications": ["Semantic computation", "Neural compression", "Knowledge representation", "Adaptive memory", "Contextual intelligence"],
        "evidence": "The framework is presently a theoretical and design-level research program with partial computational expressions in related systems. It is not represented as a completed formal calculus.",
        "questions": [
            "What minimal algebra captures contextual identity across representational levels?",
            "Can relational preservation be measured independently of reconstruction error?",
            "Where does hierocoding outperform conventional embeddings, graphs, or hierarchical codes?",
        ],
    },
    {
        "slug": "hieroboolean",
        "name": "Hieroboolean Mathematics",
        "short": "Hieroboolean",
        "maturity": "theoretical",
        "summary": "An exploratory extension of Boolean reasoning into nested, contextual, and level-dependent states, intended for systems where truth, applicability, and authority vary by context.",
        "foundations": [
            "A proposition may be active at one level, suspended at another, and conditional on relationships that are invisible to a flat Boolean representation.",
            "The research asks how logical operations should compose when contexts are nested and when lower-level states can revise higher-level commitments.",
            "The goal is not to replace Boolean logic where it works, but to characterize systems whose state cannot be represented faithfully by independent true/false variables.",
        ],
        "objectives": [
            "Define state, negation, conjunction, disjunction, implication, and revision across contextual levels.",
            "Establish consistency conditions and computational complexity bounds.",
            "Test whether the formalism clarifies arbitration, governance, memory, or semantic computation.",
        ],
        "implementations": [
            "Research remains primarily formal and exploratory. Related ideas appear in governed-system design, but no complete Hieroboolean engine is claimed.",
        ],
        "applications": ["Contextual reasoning", "Governed AI", "Semantic systems", "Adaptive control", "Formal verification research"],
        "evidence": "No independently reproduced implementation or benchmark is claimed. The present classification is theoretical framework.",
        "questions": [
            "Which operations preserve consistency under recursive context revision?",
            "Can the formalism be reduced to known many-valued, modal, or paraconsistent systems?",
            "What computational problems become clearer or more tractable under this representation?",
        ],
    },
    {
        "slug": "chaos-reduction-process",
        "name": "Chaos Reduction Process",
        "short": "CRP",
        "maturity": "implementation",
        "summary": "A control and analysis methodology for identifying, constraining, and learning from unstable dynamics without pretending that complexity has been eliminated.",
        "foundations": [
            "CRP treats instability as a measurable property of a coupled system, not as noise to be hidden by smoothing or selective reporting.",
            "Controllers, diagnostics, conservation checks, and failure records are developed together so that apparent stabilization can be distinguished from numerical artifacts.",
            "Negative results are retained. A controller that fails against a conventional baseline remains part of the research record.",
        ],
        "objectives": [
            "Characterize when recursive or adaptive control improves stability, arrival, energy use, or robustness.",
            "Separate physical effects from discretization, boundary, and estimator artifacts.",
            "Create reproducible campaigns in which failed and non-converged runs remain visible.",
        ],
        "implementations": [
            "CRP controllers and diagnostics have been exercised in SFTS and Phase Surfing computational laboratories.",
            "Reproducibility packages and simulation campaigns compare CRP with fixed-gain and conventional controllers.",
        ],
        "applications": ["Adaptive control", "Computational physics", "Simulation validation", "Robotics research", "Complex-system diagnostics"],
        "evidence": "Computational implementations exist. In the recorded SFTS campaigns, CRP did not demonstrate a reproducible advantage beyond conventional models under the tested protocols; that negative result constrains current claims.",
        "questions": [
            "Which classes of nonlinear systems benefit from CRP rather than established control methods?",
            "Can stability gains be separated from energy, momentum, and boundary-accounting artifacts?",
            "What measurement records would justify moving from simulation to physical experimentation?",
        ],
    },
    {
        "slug": "interplayed-field-theory",
        "name": "Interplayed Field Theory",
        "short": "IFT",
        "maturity": "implementation",
        "summary": "An interdisciplinary framework for modeling interacting fields, information, geometry, and computational state as coupled participants in a shared dynamical system.",
        "foundations": [
            "IFT examines how fields, boundaries, media, information, and observers or controllers modify one another rather than acting as isolated layers.",
            "The framework spans mathematical modeling, computational field solvers, quantum-circuit experiments, and exploratory engineering concepts.",
            "Simulation, analogy, and physical mechanism are kept distinct. A coupled computational field is not, by itself, evidence for a new physical force.",
        ],
        "objectives": [
            "Formalize coupled-field state variables, interaction terms, conservation accounting, and boundary conditions.",
            "Build solvers and experiments that expose where the model agrees or disagrees with conventional physics.",
            "Determine which IFT concepts produce testable predictions beyond existing field theories.",
        ],
        "implementations": [
            "IFT experiment laboratories include interactive quantum-manifold simulations, morphofield computation, and circuit experiments.",
            "A live research stack has executed real four-qubit mirror circuits through Amazon Braket DM1; those executions validate circuit operation, not speculative field claims.",
            "Phase Surfing and SFTS use IFT-related modules under strict numerical and conservation diagnostics.",
        ],
        "applications": ["Computational physics", "Quantum experiments", "Field simulation", "Advanced engineering research", "Interdisciplinary modeling"],
        "evidence": "Software implementations and bounded experiments exist. No new physical phenomenon is claimed as experimentally established, and propulsion-related interpretations remain hypotheses requiring independent measurement.",
        "questions": [
            "Which IFT terms are mathematically necessary rather than representational conveniences?",
            "What predictions differ measurably from conventional field models?",
            "How should energy, momentum, information, and boundary effects be accounted for in coupled simulations?",
        ],
    },
    {
        "slug": "phase-recursion-ontology",
        "name": "Phase Recursion Ontology",
        "short": "PRO",
        "maturity": "theoretical",
        "summary": "A philosophical and mathematical inquiry into identity, recurrence, phase, and transformation across nested cycles of becoming.",
        "foundations": [
            "Phase Recursion Ontology asks how a system can recur without simply repeating: returning to a recognizable pattern while its context, scale, or internal organization has changed.",
            "The framework connects ontology with recursion, cyclic dynamics, memory, and the persistence of form through transformation.",
            "It is presented as a work of theoretical inquiry, not as an experimentally established physical theory.",
        ],
        "objectives": [
            "Develop a precise vocabulary for phase, recurrence, identity, emergence, and transformation.",
            "Examine relationships among ontology, recursive computation, and cyclic natural systems.",
            "Prepare the manuscript for critical reading, revision, and appropriate publication pathways.",
        ],
        "implementations": [
            "A book-length manuscript exists and remains under editorial preparation.",
            "Related concepts inform HRM and Phase Surfing terminology, but software simulations do not validate the ontology.",
        ],
        "applications": ["Philosophy of science", "Recursive systems", "Complex dynamics", "Interdisciplinary theory"],
        "evidence": "The work is classified as a theoretical framework and manuscript. No peer-review or publication status is claimed on this site.",
        "questions": [
            "What distinguishes genuine phase recursion from metaphorical resemblance?",
            "Can identity through transformation be formalized without losing ontological nuance?",
            "Which claims are philosophical, mathematical, empirical, or speculative?",
        ],
    },
]



def build_home() -> None:
    divisions = [
        ("Mathematics & Computational Science", "HRM, HRMIT, Hieromathematics, Hieroboolean Mathematics, Chaos Reduction Process, IFT, and Phase Recursion Ontology.", "/mathematics/", "Foundations"),
        ("Artificial Intelligence", "EVIE, Atlantean architectures, adaptive recursive intelligence, sovereign local-first systems, and alternative computational intelligence.", "/artificial-intelligence/", "Intelligence"),
        ("Memory & Information Science", "BRMO, pVRAM, predictive coding, adaptive memory, information-theoretic compression, and resource-aware computation.", "/memory-information/", "Memory"),
        ("Physics & Advanced Engineering", "Interplayed fields, WFB, Harmonium, QAGLE, MURMM, Aeon Dawn, materials, energy, and exploratory propulsion research.", "/physics-engineering/", "Reality"),
    ]
    division_cards = "".join(
        card(title, esc(body), index=index, href=href, link_text="Enter division")
        for title, body, href, index in divisions
    )
    framework_cards = "".join(
        card(
            item["name"],
            esc(item["summary"]),
            index=item["short"],
            href=f"/mathematics/{item['slug']}/",
            link_text="Read framework",
            badges=[maturity_badge(item["maturity"])],
        )
        for item in FRAMEWORKS
    )
    body = f"""
    <section class="hero">
      <canvas class="hero-canvas" data-hero-canvas aria-hidden="true"></canvas>
      <div class="wrap hero-content">
        <p class="eyebrow">Axiom Zeta Research · Independent scientific discovery</p>
        <h1>Exploring the Foundations of <span class="gradient">Intelligence, Computation and Reality.</span></h1>
        <p class="hero-lede">Independent scientific discovery through mathematical innovation, computational experimentation and interdisciplinary engineering.</p>
        <p class="tagline">Explore. Formalize. Engineer. Validate.</p>
        <div class="hero-actions">
          <a class="button primary" href="/research/">Enter the research portal</a>
          <a class="button" href="/laboratory/">Open the experimental laboratory</a>
          <a class="button" href="{CORPORATE}/">Visit the corporate website</a>
        </div>
        <div class="hero-metrics" aria-label="Research evidence highlights">
          <div class="metric"><strong>244,488,257</strong><span>bytes in the verified full enwik9 BRMO Flash Neural benchmark; baseline reproduced, not beaten</span></div>
          <div class="metric"><strong>7</strong><span>named mathematical and computational frameworks with dedicated research pages</span></div>
          <div class="metric"><strong>6</strong><span>research maturity classes separating theory, implementation, benchmarking, reproduction, and physical validation</span></div>
          <div class="metric"><strong>0 m</strong><span>fully qualified numerical and physically validated Phase Surfing range; displacement is never relabeled as validated range</span></div>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="wrap">
        {section_head("Research divisions", "One research initiative, four connected frontiers", "Axiom Zeta Research independently develops original mathematical frameworks, computational architectures, experimental software, theoretical physics, and interdisciplinary engineering methodologies. Open science is demonstrated through publications, repositories, and reproducible research—not used as a substitute for evidence.")}
        <div class="grid two">{division_cards}</div>
      </div>
    </section>

    <section class="section">
      <div class="wrap split">
        <div>
          <p class="kicker">Scientific independence</p>
          <h2>Discovery is not dependent upon institutional permission.</h2>
          <p>Axiom Zeta Innovations develops its technologies independently. Universities, laboratories, and external researchers are welcomed as evaluators, replicators, critics, and collaborators—not as prerequisites for continued development.</p>
          <p>Scientific credibility is earned through evidence: explicit hypotheses, preserved failures, reproducible methods, maturity classifications, and claims that remain inside what the record supports.</p>
          <div class="button-row">
            <a class="button primary" href="/validation-collaboration/">Validation &amp; collaboration</a>
            <a class="button" href="/publications/">Research library</a>
          </div>
        </div>
        <div class="panel">
          <h3>Research philosophy</h3>
          <ul class="clean-list">
            <li><strong>Scientific independence</strong> — original questions do not require institutional permission.</li>
            <li><strong>Intellectual sovereignty</strong> — public research and protected implementation can coexist.</li>
            <li><strong>Mathematical rigor</strong> — definitions, invariants, and failure conditions matter.</li>
            <li><strong>Reproducible experimentation</strong> — methods and limitations travel with results.</li>
            <li><strong>Responsible innovation</strong> — speculative mechanisms are never marketed as established technology.</li>
            <li><strong>Computational accessibility</strong> — efficiency research should widen who can build and investigate.</li>
            <li><strong>Interdisciplinary discovery</strong> — mathematics, intelligence, memory, and physics inform one another.</li>
            <li><strong>Human advancement</strong> — knowledge should increase human agency.</li>
          </ul>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="wrap">
        {section_head("Mathematical foundations", "Frameworks before claims", "Each framework is presented through conceptual foundations, mathematical objectives, computational implementations, applications, evidence, and unresolved questions.")}
        <div class="grid three">{framework_cards}</div>
      </div>
    </section>

    <section class="section">
      <div class="wrap">
        {section_head("Evidence discipline", "What exists, what was measured, and what remains unproven")}
        <div class="grid three">
          {card("BRMO Flash Neural", "The full 1,000,000,000-byte enwik9 corpus compressed to <strong>244,488,257 bytes</strong> and decompressed with SHA-256 verification. The result exactly reproduced the recorded baseline; it did not beat it.", index="Internally benchmarked", href="/validation-collaboration/#evidence", link_text="Inspect evidence record", badges=[maturity_badge("benchmarked")])}
          {card("EVIE AZ-LLM", "A 2.49-billion-parameter architecture is defined and mechanics-tested. Full 2.5B training has not been performed, and smaller bounded runs are not presented as capability proof.", index="Experimental prototype", href="/artificial-intelligence/", link_text="Inspect AI division", badges=[maturity_badge("prototype")])}
          {card("Phase Surfing", "Maximum simulated displacement, controlled numerical arrival, fully qualified numerical range, and physically validated range are reported as separate quantities. The last two remain <strong>0 m</strong>.", index="Numerical research", href="/physics-engineering/", link_text="Inspect physics division", badges=[maturity_badge("implementation")])}
        </div>
      </div>
    </section>

    <section class="section">
      <div class="wrap">
        {section_head("Relationship between domains", "Complementary expressions of the same technological vision")}
        <div class="domain-compare">
          <article class="domain-card">
            <p class="domain-url">axiomzetainnovations.com</p>
            <h3>Corporate identity</h3>
            <p>Flagship technologies, commercial opportunities, intellectual property, licensing, investment, and enterprise solutions.</p>
            <a class="card-link" href="{CORPORATE}/">Visit Axiom Zeta Innovations →</a>
          </article>
          <article class="domain-card research">
            <p class="domain-url">axiomzeta-innovations.com</p>
            <h3>Scientific research</h3>
            <p>Scientific foundations, mathematical frameworks, theoretical research, experimental engineering, publications, repositories, and independent validation.</p>
            <a class="card-link" href="/research/">Explore Axiom Zeta Research →</a>
          </article>
        </div>
      </div>
    </section>
    """
    write_page(
        "index.html",
        layout(
            title="Exploring the Foundations of Intelligence, Computation and Reality",
            description="Axiom Zeta Research is the scientific research and experimental engineering portal of Axiom Zeta Innovations: mathematics, artificial intelligence, memory science, physics, publications, repositories, and validation.",
            path="/",
            body=body,
        ),
    )


def build_research_overview() -> None:
    body = f"""
    {page_hero("Research overview", "Independent research, organized around evidence", "Axiom Zeta Research develops original frameworks and experimental systems across mathematics, intelligence, memory, information, physics, and advanced engineering. The portal preserves the distinction between an idea, an implementation, a benchmark, an independent reproduction, and a physically validated phenomenon.", breadcrumb="Research Overview")}
    <section class="section">
      <div class="wrap">
        {section_head("Research architecture", "Four divisions, one validation discipline")}
        <div class="grid two">
          {card("Mathematics & Computational Science", "The formal substrate: recursive manifolds, contextual mathematics, chaos reduction, interplayed fields, and phase recursion.", index="Division 01", href="/mathematics/")}
          {card("Artificial Intelligence", "EVIE, Atlantean, adaptive recursive intelligence, sovereign local-first systems, neural compression, and alternative architectures.", index="Division 02", href="/artificial-intelligence/")}
          {card("Memory & Information Science", "BRMO and pVRAM research into predictive modeling, adaptive memory, storage efficiency, and resource-aware intelligent computation.", index="Division 03", href="/memory-information/")}
          {card("Physics & Advanced Engineering", "Exploratory field theory, WFB, Harmonium, QAGLE, MURMM, Aeon Dawn, materials, energy, and propulsion methodologies.", index="Division 04", href="/physics-engineering/")}
        </div>
      </div>
    </section>
    <section class="section">
      <div class="wrap split">
        <div>
          <p class="kicker">Preserved research program</p>
          <h2>Triunity Intelligence and the Thoth workbenches</h2>
          <p>The former homepage has been preserved and restructured as a research program rather than a recruiting brief. Its auditable propose–arbitrate–commit–ledger–replay architecture, three Thoth instruments, Quadra Seer Governing Sanctum, EVIE AZ-LLM, Aegis Desk MT5, and hrmit-equalibra records remain available with updated status language.</p>
          <div class="button-row"><a class="button primary" href="/research/triunity/">Open the Triunity research record</a></div>
        </div>
        <div class="panel">
          <h3>What changed in the augmentation</h3>
          <ul class="clean-list">
            <li>The site identity is now <strong>Axiom Zeta Research</strong>, not a collaborator-recruiting page.</li>
            <li>Outdated institutional-dependency and funding-initiative framing has been removed.</li>
            <li>Outdated accountability-system references have been removed from the research portal.</li>
            <li>Former collaborator affiliations are not carried forward.</li>
            <li>Existing verified project material is preserved under the appropriate research divisions.</li>
            <li>Claims now carry maturity classifications and explicit limitations.</li>
          </ul>
        </div>
      </div>
    </section>
    <section class="section">
      <div class="wrap">
        {section_head("Research maturity", "A claim is only as strong as its evidence class", "Classifications are assigned conservatively. A working simulation is not physical validation, an internal benchmark is not independent reproduction, and a defined architecture is not a trained model.")}
        <div class="maturity-scale">
          <div class="maturity-step"><span>01</span><strong>Theoretical Framework</strong><p>Definitions, hypotheses, formal structure, or manuscript.</p></div>
          <div class="maturity-step"><span>02</span><strong>Computational Implementation</strong><p>Executable model, solver, architecture, or research software.</p></div>
          <div class="maturity-step"><span>03</span><strong>Experimental Prototype</strong><p>Integrated system exercised under bounded conditions.</p></div>
          <div class="maturity-step"><span>04</span><strong>Internally Benchmarked</strong><p>Measured against a stated baseline with recorded configuration.</p></div>
          <div class="maturity-step"><span>05</span><strong>Independently Reproduced</strong><p>External replication using supplied methods or artifacts.</p></div>
          <div class="maturity-step"><span>06</span><strong>Physically Validated</strong><p>Measured physical phenomenon under controlled conditions.</p></div>
        </div>
      </div>
    </section>
    <section class="section">
      <div class="wrap">
        <p class="quote">“Discovery is not dependent upon institutional permission. <em>Scientific credibility is earned through evidence.</em>”</p>
      </div>
    </section>
    """
    write_page(
        "research/index.html",
        layout(
            title="Research Overview",
            description="Overview of Axiom Zeta Research divisions, preserved Triunity research, maturity classifications, and evidence discipline.",
            path="/research/",
            body=body,
            current="/research/",
        ),
    )


def build_mathematics() -> None:
    cards = "".join(
        card(
            item["name"],
            esc(item["summary"]),
            index=item["short"],
            href=f"/mathematics/{item['slug']}/",
            link_text="Open dedicated framework page",
            badges=[maturity_badge(item["maturity"])],
        )
        for item in FRAMEWORKS
    )
    body = f"""
    {page_hero("Mathematics & Computational Science", "Formal structures for recursive intelligence and reality", "This division develops the mathematical language beneath Axiom Zeta systems: recursive manifolds, contextual representation, chaos reduction, interplayed fields, and phase recursion. Each framework retains its nuance and its unresolved questions.", breadcrumb="Mathematics & Computational Science")}
    <section class="section">
      <div class="wrap">
        <div class="formula" aria-label="Recursive state transition expression">S<sub>t+1</sub> = A( P<sub>1</sub>(S<sub>t</sub>), P<sub>2</sub>(S<sub>t</sub>), …, P<sub>n</sub>(S<sub>t</sub>) ) &nbsp;·&nbsp; L<sub>t+1</sub> = L<sub>t</sub> ⊕ record(S<sub>t</sub>, proposals, arbitration, S<sub>t+1</sub>)</div>
        <div class="callout"><p><strong>Interpretation:</strong> mechanisms propose transitions from a structured state; an arbitrator commits one successor state; the ledger preserves disagreement, evidence, and the basis for replay. The expression is a research schema, not a claim that every framework reduces to this single equation.</p></div>
      </div>
    </section>
    <section class="section">
      <div class="wrap">
        {section_head("Dedicated framework pages", "Seven frameworks, presented without flattening them")}
        <div class="grid two">{cards}</div>
      </div>
    </section>
    <section class="section">
      <div class="wrap split">
        <div>
          <p class="kicker">Formalization standard</p>
          <h2>Nuance is not vagueness</h2>
          <p>HRMIT is not reduced exclusively to topology. BRMO is not reduced exclusively to compression. Hieromathematics is not reduced exclusively to hierarchical processing. A framework may connect geometry, semantics, memory, control, and computation while still requiring precise definitions for each claim.</p>
        </div>
        <div class="panel">
          <h3>Every framework page records</h3>
          <ul class="clean-list">
            <li>Conceptual foundations</li>
            <li>Mathematical objectives</li>
            <li>Computational implementations</li>
            <li>Research applications</li>
            <li>Experimental evidence and limitations</li>
            <li>Outstanding research questions</li>
            <li>Conservative maturity classification</li>
          </ul>
        </div>
      </div>
    </section>
    """
    write_page(
        "mathematics/index.html",
        layout(
            title="Mathematics & Computational Science",
            description="HRM, HRMIT, Hieromathematics, Hieroboolean Mathematics, Chaos Reduction Process, Interplayed Field Theory, and Phase Recursion Ontology.",
            path="/mathematics/",
            body=body,
            current="/mathematics/",
        ),
    )

    for item in FRAMEWORKS:
        foundations = "".join(f"<li>{esc(text)}</li>" for text in item["foundations"])
        objectives = "".join(f"<li>{esc(text)}</li>" for text in item["objectives"])
        implementations = "".join(f"<li>{esc(text)}</li>" for text in item["implementations"])
        applications = "".join(badge(text) for text in item["applications"])
        questions = "".join(f"<li>{esc(text)}</li>" for text in item["questions"])
        body = f"""
        {page_hero(item["short"] + " · Mathematical framework", item["name"], esc(item["summary"]), breadcrumb="Mathematics / " + item["short"], badges=[maturity_badge(item["maturity"])])}
        <section class="section">
          <div class="wrap split">
            <div>
              <p class="kicker">Conceptual foundations</p>
              <h2>What the framework is trying to make precise</h2>
              <ul class="clean-list">{foundations}</ul>
            </div>
            <div class="panel">
              <h3>Mathematical objectives</h3>
              <ul class="clean-list">{objectives}</ul>
            </div>
          </div>
        </section>
        <section class="section">
          <div class="wrap grid two">
            <article class="card">
              <div class="card-index">Computational implementations</div>
              <h3>Where the framework becomes executable</h3>
              <ul class="clean-list">{implementations}</ul>
            </article>
            <article class="card">
              <div class="card-index">Research applications</div>
              <h3>Domains of investigation</h3>
              <div class="badge-row">{applications}</div>
              <p>Application areas identify research relevance. They do not imply validated performance in every listed domain.</p>
            </article>
          </div>
        </section>
        <section class="section">
          <div class="wrap split">
            <div>
              <p class="kicker">Experimental evidence</p>
              <h2>Evidence and limitations</h2>
              <p>{esc(item["evidence"])}</p>
              <div class="badge-row">{maturity_badge(item["maturity"])}</div>
            </div>
            <div class="panel">
              <h3>Outstanding research questions</h3>
              <ul class="clean-list">{questions}</ul>
            </div>
          </div>
        </section>
        <section class="section compact">
          <div class="wrap button-row">
            <a class="button" href="/mathematics/">All mathematical frameworks</a>
            <a class="button" href="/validation-collaboration/#evidence">Evidence records</a>
            <a class="button" href="/laboratory/">Experimental laboratory</a>
          </div>
        </section>
        """
        write_page(
            f"mathematics/{item['slug']}/index.html",
            layout(
                title=item["name"],
                description=item["summary"],
                path=f"/mathematics/{item['slug']}/",
                body=body,
                current="/mathematics/",
                schema_type="TechArticle",
            ),
        )



def program_card(title: str, status: str, maturity: str, body: str, facts: list[str]) -> str:
    fact_html = "".join(f"<li>{esc(fact)}</li>" for fact in facts)
    return f"""
      <article class="card">
        <div class="card-index">{esc(status)}</div>
        <h3>{esc(title)}</h3>
        <div class="badge-row">{maturity_badge(maturity)}</div>
        <p>{body}</p>
        <ul class="clean-list">{fact_html}</ul>
      </article>
    """


def build_ai() -> None:
    programs = [
        program_card(
            "EVIE AZ-LLM",
            "Functioning research platform · larger model defined",
            "prototype",
            "EVIE is Axiom Zeta’s sovereign intelligence family. AZ-LLM combines a conventional Transformer scientific control, experimental HRMIT field dynamics, persistent memory research, local inference, and gate-based evaluation.",
            [
                "10.7M-parameter Transformer control implemented and tested.",
                "Bounded CPU training produced word-like, not coherent, samples; no capability claim follows.",
                "2.49B-parameter field-residual configuration defined; 73 CPU mechanics tests recorded.",
                "Full 2.5B training has not been performed; 80 GB-class GPU requirements remain a commissioning constraint.",
            ],
        ),
        program_card(
            "EVIE Neuromorphic Edge",
            "Experimental prototype research",
            "prototype",
            "A local-first hybrid architecture combining Transformer language modeling, field-modulated spiking neural networks, adaptive neural state, and pVRAM memory management for personal and edge computation.",
            [
                "128M-class research line identified by the program name and architecture work.",
                "Designed for sovereign operation on constrained hardware.",
                "No benchmark superiority or production-readiness claim is made.",
            ],
        ),
        program_card(
            "EVIE-CE",
            "Integration research",
            "implementation",
            "EVIE-CE is the coordination and compression-facing EVIE variant referenced by the BRMO–EVIE–Atlantean hybrid program. Its role is to connect predictive modeling, adaptive memory, and resource-aware execution.",
            [
                "Treated as an integration architecture rather than a separately validated model.",
                "Public claims remain limited until a dedicated benchmark record is published.",
            ],
        ),
        program_card(
            "Atlantean Neural Architecture",
            "Experimental architecture",
            "implementation",
            "Atlantean research develops field-modulated neural computation with explicit equations, discretization, stability conditions, and falsifiable evaluation criteria.",
            [
                "Revised specification records corrected field equations and stability constraints.",
                "Mechanisms must be compared against conventional controls at matched compute.",
                "No performance advantage is asserted before controlled evaluation.",
            ],
        ),
        program_card(
            "Atlantean Linear",
            "Conceptual research track",
            "theoretical",
            "Atlantean Linear explores whether field-residual and recursive mechanisms can be expressed through more economical linear or near-linear computational paths without losing adaptive behavior.",
            [
                "Research objective: reduce computational cost while preserving state quality.",
                "No completed benchmark or production implementation is claimed.",
            ],
        ),
        program_card(
            "Adaptive & Recursive Intelligence",
            "Cross-cutting research",
            "implementation",
            "Mechanisms propose, arbitrate, commit, record, and replay. Recursive state revision is studied as an alternative to treating intelligence as a single irreversible forward pass.",
            [
                "Implemented in Triunity and Thoth research workbenches.",
                "Calibration, attribution, and adaptive learning remain open validation stages.",
            ],
        ),
        program_card(
            "Sovereign & Local-First AI",
            "Architectural requirement",
            "prototype",
            "Models, memory, and reasoning should be capable of operating under the user’s control, with explicit boundaries around data, providers, and consequential action.",
            [
                "Local inference and provider-independent interfaces are active design goals.",
                "Confirmation-gated action separates proposal from execution.",
                "Privacy claims require implementation-specific audit, not branding.",
            ],
        ),
        program_card(
            "Neural Compression & Predictive Modeling",
            "Benchmarked components",
            "benchmarked",
            "Prediction is studied both as intelligence and as information reduction: a model that anticipates structure can represent data, memory, and computation more efficiently.",
            [
                "BRMO Flash Neural full enwik9 result is internally benchmarked and verified.",
                "Neural-coded calls were zero in that run; the result belongs to the context-mixing path.",
                "Hybrid neural paths remain a separate research step.",
            ],
        ),
        program_card(
            "Alternative Computational Intelligence",
            "Architecture portfolio",
            "theoretical",
            "Axiom Zeta maintains multiple computational hypotheses—recursive manifolds, field dynamics, spiking systems, symbolic governance, predictive memory, and governed multi-mechanism arbitration—so that evidence can select among them.",
            [
                "Architectural diversity is deliberate.",
                "Conventional controls remain mandatory.",
                "Disabled or unmeasured mechanisms are labeled as such.",
            ],
        ),
    ]
    body = f"""
    {page_hero("Artificial Intelligence", "Architectural diversity, disciplined by controls", "The AI division distinguishes functioning prototypes, models undergoing training, defined-but-untrained configurations, and conceptual research. Training methodology, computational requirements, and benchmarking status travel with every program.", breadcrumb="Artificial Intelligence")}
    <section class="section">
      <div class="wrap">
        <div class="callout"><p><strong>Status language matters.</strong> “Defined” means the architecture and parameter count are specified. “Mechanics-tested” means the machinery runs under bounded tests. “Trained” requires a recorded training run. “Capable” requires held-out evaluation. These categories are never interchanged.</p></div>
        <div class="grid two">{''.join(programs)}</div>
      </div>
    </section>
    <section class="section">
      <div class="wrap">
        {section_head("Training and benchmarking", "How EVIE claims are earned")}
        <div class="table-wrap">
          <table>
            <thead><tr><th>Program</th><th>Present state</th><th>Compute / requirement</th><th>Evidence boundary</th></tr></thead>
            <tbody>
              <tr><td><strong>AZ-Transformer control</strong></td><td>Implemented; bounded CPU runs</td><td>CPU research configuration</td><td>Scientific control, not a capability demonstration</td></tr>
              <tr><td><strong>HRMIT field dynamics</strong></td><td>Experimental paths under gates</td><td>Matched-compute comparisons required</td><td>No superiority claim</td></tr>
              <tr><td><strong>EVIE 2.49B</strong></td><td>Defined; mechanics tests recorded</td><td>BF16-capable 80 GB-class GPU; roughly 70 GiB free for pilot</td><td>Full training not performed</td></tr>
              <tr><td><strong>EVIE Neuromorphic Edge</strong></td><td>Prototype architecture</td><td>Edge-oriented; device benchmarks pending</td><td>No production claim</td></tr>
              <tr><td><strong>Atlantean Linear</strong></td><td>Conceptual track</td><td>To be established by implementation</td><td>No benchmark claim</td></tr>
            </tbody>
          </table>
        </div>
      </div>
    </section>
    <section class="section">
      <div class="wrap split">
        <div>
          <p class="kicker">Preserved systems</p>
          <h2>Triunity, Thoth, and Quadra Seer</h2>
          <p>The audited Triunity substrate and Thoth workbenches remain part of the AI research record. They demonstrate governed arbitration and replayable state, while their predictive limitations remain explicit.</p>
          <div class="button-row"><a class="button primary" href="/research/triunity/">Open preserved research record</a></div>
        </div>
        <div class="panel">
          <h3>Evaluation gates</h3>
          <ul class="clean-list">
            <li>Mechanics and unit tests before training claims.</li>
            <li>Conventional controls at matched compute.</li>
            <li>Held-out data for language and prediction claims.</li>
            <li>Calibration and attribution for forecasting systems.</li>
            <li>Resource measurements for sovereignty and edge claims.</li>
            <li>Negative results preserved in the evidence record.</li>
          </ul>
        </div>
      </div>
    </section>
    """
    write_page(
        "artificial-intelligence/index.html",
        layout(
            title="Artificial Intelligence Research",
            description="EVIE AZ-LLM, EVIE Neuromorphic Edge, EVIE-CE, Atlantean architectures, sovereign local-first AI, neural compression, and alternative computational intelligence.",
            path="/artificial-intelligence/",
            body=body,
            current="/artificial-intelligence/",
        ),
    )


def build_memory() -> None:
    programs = [
        program_card("BRMO", "Multifaceted memory and information program", "implementation", "BRMO is a computational and memory-optimization initiative extending beyond conventional file compression into predictive modeling, adaptive storage, deduplication, delta representation, integrity verification, and resource-aware execution.", ["Repository naming also appears as BMRO in several public projects; repository names are retained verbatim.", "Research spans native engines, hybrid neural paths, memory policy, and storage architecture."]),
        program_card("BRMO Flash Extreme", "Native compression engine", "benchmarked", "Flash Extreme / Apex90 is a high-performance lossless compression line built around context mixing, match modeling, and predictive state.", ["Native C++17 CPU engine.", "Full enwik9 benchmark completed and binary-verified.", "Result reproduced the recorded baseline exactly."]),
        program_card("BRMO Flash Neural", "Hutter Prize research line", "benchmarked", "Flash Neural investigates the boundary between classical context mixing and neural prediction for large-corpus lossless compression.", ["1,000,000,000 bytes → 244,488,257 bytes.", "1.9559 bits per byte.", "Neural-coded calls: 0 in the verified full run."]),
        program_card("BRMO–EVIE–Atlantean Hybrid", "Private integration research", "prototype", "A unified hybrid architecture connecting BRMO compression, EVIE-CE coordination, Atlantean field mechanisms, and adaptive memory.", ["Repository is private; no public source link is provided.", "Integration status is not represented as a benchmark result."]),
        program_card("BRMO Nexus", "Private adaptive-storage research", "prototype", "Nexus explores adaptive storage and resource optimization across larger computational systems, including placement, retention, and retrieval policy.", ["Repository is private; no public source link is provided.", "Claims await a published benchmark record."]),
        program_card("pVRAM", "Intelligent memory resource management", "benchmarked", "pVRAM studies how predictive policy can allocate scarce memory across models, contexts, caches, and computational state.", ["BRMO-pVRAM v0.2.0 is the adopted source of record.", "37 tests passed and 1 CUDA-dependent test skipped in reproduced testing.", "LRU remains the default; T3n policy remains advisory after benchmark review."]),
        program_card("Adaptive Memory Management", "Cross-cutting research", "implementation", "Memory is treated as an active computational resource whose retention, compression, migration, and eviction decisions affect intelligence and cost.", ["Policy must be measured against LRU and other conventional baselines.", "Locality, frequency, prediction, and reconstruction cost are separate variables."]),
        program_card("Information-Theoretic Compression", "Mathematical research", "implementation", "Entropy, redundancy, context, prediction error, and model cost determine whether a representation is genuinely smaller once the decoder and side information are included.", ["Archive size alone is insufficient for a complete claim.", "Decompression time, memory, executable size, and verification are part of the record."]),
        program_card("Predictive Coding", "Cross-cutting research", "implementation", "Systems encode what a model cannot already predict. The same principle connects compression, perception, memory consolidation, and efficient inference.", ["Prediction quality must be measured on held-out data.", "Model cost cannot be hidden outside the accounting boundary."]),
        program_card("Resource-Aware Computational Systems", "Accessibility objective", "prototype", "Efficiency research aims to reduce storage, memory, energy, and hardware requirements so intelligent computing becomes more accessible and more sovereign.", ["Accessibility is an engineering metric, not only a philosophy.", "Savings must survive end-to-end measurement."]),
    ]
    body = f"""
    {page_hero("Memory & Information Science", "Memory as an active computational substrate", "BRMO is not merely a file compressor. It is a multifaceted program in predictive modeling, adaptive memory, storage efficiency, information theory, and resource-aware intelligent computation.", breadcrumb="Memory & Information Science")}
    <section class="section">
      <div class="wrap">
        <div class="grid three">
          <article class="card"><div class="card-index">Verified benchmark</div><h3>244,488,257 bytes</h3><p>Full enwik9 compression result from 1,000,000,000 input bytes.</p></article>
          <article class="card"><div class="card-index">Compression time</div><h3>4,017 seconds</h3><p>CPU runtime on the recorded Colab configuration.</p></article>
          <article class="card"><div class="card-index">Verification</div><h3>SHA-256 passed</h3><p>Decompression restored all 1,000,000,000 bytes; delta versus baseline was exactly zero.</p></article>
        </div>
        <div class="callout"><p><strong>Honest interpretation:</strong> the verified run reproduced the baseline. It established a reproducible reference point for future hybrid and neural work; it did not establish a new compression record.</p></div>
      </div>
    </section>
    <section class="section">
      <div class="wrap">
        {section_head("Research programs", "Compression, memory, prediction, and resource intelligence")}
        <div class="grid two">{''.join(programs)}</div>
      </div>
    </section>
    <section class="section">
      <div class="wrap split">
        <div>
          <p class="kicker">Computational accessibility</p>
          <h2>Efficiency widens the frontier</h2>
          <p>Reducing computational resource consumption is not only an optimization exercise. Smaller models, smarter memory, and better representations determine who can run intelligent systems locally, which devices can participate, and how much energy discovery requires.</p>
          <div class="button-row"><a class="button primary" href="/laboratory/#compression-lab">Try the compression laboratory</a><a class="button" href="/laboratory/#memory-lab">Try the memory-policy simulator</a></div>
        </div>
        <div class="panel">
          <h3>Accounting boundary</h3>
          <ul class="clean-list">
            <li>Compressed archive size</li>
            <li>Decoder and model size</li>
            <li>Compression and decompression time</li>
            <li>Peak memory and storage</li>
            <li>Energy and hardware requirements</li>
            <li>Exact reconstruction and integrity verification</li>
            <li>Baseline identity and configuration</li>
          </ul>
        </div>
      </div>
    </section>
    """
    write_page(
        "memory-information/index.html",
        layout(
            title="Memory & Information Science",
            description="BRMO, BRMO Flash Extreme, BRMO Flash Neural, BRMO-EVIE-Atlantean Hybrid, BRMO Nexus, pVRAM, adaptive memory, predictive coding, and resource-aware computation.",
            path="/memory-information/",
            body=body,
            current="/memory-information/",
        ),
    )


def build_physics() -> None:
    programs = [
        program_card("Interplayed Field Theory", "Mathematical and computational research", "implementation", "Coupled-field modeling across computation, quantum experiments, morphofield systems, and exploratory engineering.", ["Software and bounded experiments exist.", "No new physical force or propulsion mechanism is claimed as established."]),
        program_card("WFB Physics", "Numerical hypothesis research", "implementation", "Wave-form bridging research examines phase, coherence, superposition, propagation delay, and field interaction under explicit energy and momentum accounting.", ["Matched-energy tests did not demonstrate a standalone WFB advantage in the recorded Phase Surfing campaign.", "Numerical displacement is not physical validation."]),
        program_card("Harmonium", "Materials and energy research", "theoretical", "Harmonium is an advanced materials and energy research family, including SetSilk Bio-C and related bio-inspired material concepts.", ["Whitepaper and technology records exist.", "Performance, manufacturing, and application claims require controlled material testing.", "No institutional endorsement is implied."]),
        program_card("Phase Recursion Ontology", "Theoretical framework", "theoretical", "A manuscript-length inquiry into phase, recurrence, identity, and transformation.", ["Editorial preparation continues.", "No peer-review status is claimed."]),
        program_card("Quantum Adaptive Geometric Lattice Engineering", "QAGLE · formalized research", "implementation", "QAGLE explores adaptive geometric lattice structures, field coupling, and computational diagnostics. The formally approved terminology is used where available.", ["QAGLE Formalized v1.1 manuscript exists.", "Simulation modules do not establish physical lattice effects."]),
        program_card("MURMM", "Exploratory propulsion research", "theoretical", "MURMM / MMURM terminology appears in resonant plasma and advanced propulsion architecture research, including the UST–MMURM phase of Aeon Dawn.", ["Spelling variants are preserved when referring to source documents.", "No flight hardware or validated thrust claim is made."]),
        program_card("Aeon Dawn Ascendant", "Interplanetary architecture concept", "theoretical", "A four-phase Mars transit architecture combining conventional departure, nuclear-electric power, inertial coast systems, and exploratory resonant plasma concepts.", ["Concept site and calculators are operational.", "Targets are hypotheses, not promises.", "Not built, flown, or tested as an integrated spacecraft."]),
        program_card("Advanced Propulsion Methodologies", "Exploratory engineering", "implementation", "Computational laboratories compare departure-only, dual-station, conventional capture, and field-coordinated configurations under separate classifications.", ["Arrival gains from conventional capture are not evidence for departure-only field propulsion.", "Qualified and validated ranges remain separately reported."]),
        program_card("Electromagnetic & Field Interactions", "Simulation and diagnostics", "implementation", "Research examines field superposition, boundary layers, plasma coupling, propagation, coherence, and conservation diagnostics.", ["Boundary and estimator artifacts are treated as research findings, not hidden.", "Conventional physics remains the reference plant."]),
        program_card("Materials & Energy Research", "Interdisciplinary program", "theoretical", "Harmonium, SynaptiGel, graphene-composite concepts, energy storage, and resonant conditioning are investigated as enabling technologies.", ["Material performance requires sample-level measurement.", "System targets do not substitute for component evidence."]),
    ]
    body = f"""
    {page_hero("Physics & Advanced Engineering", "Exploratory physics without inflated maturity", "Mathematical hypotheses, numerical simulations, computational demonstrations, and physically validated phenomena are labeled separately. Theoretical propulsion systems and speculative mechanisms are not portrayed as experimentally established technologies.", breadcrumb="Physics & Advanced Engineering")}
    <section class="section" id="aeon-dawn">
      <div class="wrap">
        {section_head("Classification discipline", "Four quantities that must never be collapsed")}
        <div class="grid four">
          <article class="card"><div class="card-index">Phase Surfing anchor</div><h3>52.948 m</h3><p>Maximum simulated displacement: near-departure impulse plus ballistic coast, not sustained coupling.</p></article>
          <article class="card"><div class="card-index">Controlled arrival</div><h3>2.274 m</h3><p>Maximum controlled numerical arrival under the recorded anchor conditions.</p></article>
          <article class="card"><div class="card-index">Fully qualified</div><h3>0 m</h3><p>Fully qualified numerical range remains zero while gates and convergence issues remain unresolved.</p></article>
          <article class="card"><div class="card-index">Physically validated</div><h3>0 m</h3><p>No physical experiment has validated the proposed transport effect.</p></article>
        </div>
        <div class="callout"><p><strong>VAL-08 remains failed</strong> under the default ion model. The implemented model moves an inert payload continuously through ordinary three-dimensional space; the original TFSR oscillatory-state hypothesis remains untested by this software.</p></div>
      </div>
    </section>
    <section class="section">
      <div class="wrap">
        {section_head("Research programs", "Fields, materials, energy, and advanced engineering")}
        <div class="grid two">{''.join(programs)}</div>
      </div>
    </section>
    <section class="section">
      <div class="wrap split">
        <div>
          <p class="kicker">Operational research tools</p>
          <h2>Simulators are instruments, not proof</h2>
          <p>Existing functional tools are integrated where appropriate and labeled by what they actually compute. A calculator can clarify a hypothesis while leaving its physical truth unresolved.</p>
          <div class="button-row">
            <a class="button primary" href="https://phase-surfing.vercel.app" rel="noopener">Phase Surfing Laboratory</a>
            <a class="button" href="https://aeon-dawn-ascendant-propulsion.vercel.app/" rel="noopener">Aeon Dawn concept site</a>
            <a class="button" href="/laboratory/#field-lab">Field superposition laboratory</a>
          </div>
        </div>
        <div class="panel">
          <h3>Evidence labels used here</h3>
          <ul class="clean-list">
            <li><span class="status-dot theory"></span><strong>Hypothesis</strong> — mathematical or conceptual proposal.</li>
            <li><span class="status-dot dev"></span><strong>Simulation</strong> — numerical behavior under stated assumptions.</li>
            <li><span class="status-dot"></span><strong>Computational demonstration</strong> — executable system or bounded experiment.</li>
            <li><strong>Physically validated</strong> — reserved for controlled measurement of the claimed phenomenon.</li>
          </ul>
        </div>
      </div>
    </section>
    """
    write_page(
        "physics-engineering/index.html",
        layout(
            title="Physics & Advanced Engineering",
            description="Interplayed Field Theory, WFB Physics, Harmonium, Phase Recursion Ontology, QAGLE, MURMM, Aeon Dawn, propulsion, field interactions, materials, and energy research.",
            path="/physics-engineering/",
            body=body,
            current="/physics-engineering/",
        ),
    )



def build_laboratory() -> None:
    body = f"""
    {page_hero("Experimental Research Laboratory", "Interactive instruments for mathematical and computational discovery", "The laboratory integrates operational demonstrations, bounded simulations, benchmark records, and clearly labeled development concepts. Every instrument states what it computes and what it does not prove.", breadcrumb="Experimental Laboratory", badges=[badge("Operational demonstrations", "emerald"), badge("ARVE emerging infrastructure", "amber")])}
    <section class="section">
      <div class="wrap split">
        <div>
          <p class="kicker">ARVE</p>
          <h2>Axiom Research &amp; Validation Engine</h2>
          <p>ARVE is an emerging research-infrastructure initiative for reproducible experimentation, simulation, benchmarking, evidence classification, and scientific validation. Its purpose is to connect hypotheses, configurations, baselines, results, limitations, and reproduction instructions in one auditable record.</p>
          <div class="badge-row">{badge("Emerging infrastructure", "amber")}{maturity_badge("implementation")}</div>
        </div>
        <div class="panel">
          <h3>Laboratory status</h3>
          <ul class="clean-list">
            <li><span class="status-dot"></span><strong>Operational</strong> — manifold visualizer, entropy and gzip reference measurement, memory-policy simulator, Triunity arbitration toy, field superposition visualizer.</li>
            <li><span class="status-dot"></span><strong>Operational external tools</strong> — Phase Surfing Computational Laboratory and Aeon Dawn phase explorer.</li>
            <li><span class="status-dot dev"></span><strong>Under development</strong> — unified ARVE experiment registry, dataset browser, neural-training visualization, and automated reproduction packets.</li>
            <li><span class="status-dot theory"></span><strong>Conceptual</strong> — physical validation workflows awaiting measurement records and laboratory protocols.</li>
          </ul>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="wrap">
        {section_head("Interactive instruments", "Run bounded experiments in the browser")}
        <div class="lab-grid">
          <article class="lab-card wide" id="manifold-lab">
            <div class="card-index">Operational · Mathematical simulation</div>
            <h3>Recursive Manifold Visualizer</h3>
            <p>Explore how twist, recursion depth, and phase alter a helical state structure. This is a geometric visualization, not a measurement of intelligence or physical space.</p>
            <div class="lab-visual"><canvas data-manifold-canvas aria-label="Interactive recursive manifold visualization"></canvas></div>
            <div class="controls">
              <label>Twist<input id="manifold-twist" type="range" min="0" max="6" step="0.1" value="2.4"><output id="manifold-twist-output">2.4</output></label>
              <label>Recursion depth<input id="manifold-depth" type="range" min="1" max="9" step="1" value="5"><output id="manifold-depth-output">5</output></label>
              <label>Phase<input id="manifold-phase" type="range" min="0" max="6.28" step="0.05" value="0.8"><output id="manifold-phase-output">0.8</output></label>
            </div>
          </article>

          <article class="lab-card" id="compression-lab">
            <div class="card-index">Operational · Compression demonstration</div>
            <h3>Entropy &amp; Reference Compression</h3>
            <p>Edit the sample to measure byte entropy and browser-native gzip size locally. Gzip is a reference instrument, not a BRMO result.</p>
            <label for="compression-input" class="small">Sample text</label>
            <textarea id="compression-input" rows="7">Axiom Zeta Research explores recursive intelligence, adaptive memory, predictive coding, and reproducible scientific experimentation. Structure repeated with variation becomes information that a predictive system can represent more efficiently.</textarea>
            <div class="readout">
              <div><span>Original</span><strong id="compression-original">—</strong></div>
              <div><span>Entropy</span><strong id="compression-entropy">—</strong></div>
              <div><span>Gzip reference</span><strong id="compression-gzip">—</strong></div>
            </div>
            <p class="small" id="compression-note"></p>
          </article>

          <article class="lab-card" id="memory-lab">
            <div class="card-index">Operational · Memory optimization experiment</div>
            <h3>Memory-Policy Simulator</h3>
            <p>Compare least-recently-used eviction with a simple frequency-and-next-use predictive policy on a deterministic synthetic workload.</p>
            <div class="controls">
              <label>Cache capacity<input id="memory-capacity" type="range" min="3" max="18" step="1" value="8"><output id="memory-capacity-output">8</output></label>
              <label>Locality<input id="memory-locality" type="range" min="0" max="0.95" step="0.05" value="0.7"><output id="memory-locality-output">0.70</output></label>
              <label>Run<button class="button primary" id="run-memory-sim" type="button">Run simulation</button></label>
            </div>
            <div class="readout">
              <div><span>LRU hit rate</span><strong id="memory-lru">—</strong></div>
              <div><span>Predictive hit rate</span><strong id="memory-predictive">—</strong></div>
              <div><span>Difference</span><strong id="memory-delta">—</strong></div>
            </div>
            <p class="small">Synthetic workload. A favorable result here does not establish pVRAM performance on real model or storage traces.</p>
          </article>

          <article class="lab-card" id="triunity-lab">
            <div class="card-index">Operational · Computational experiment</div>
            <h3>Triunity Arbitration in Miniature</h3>
            <p>Three mechanisms propose changes, an arbitrator commits one state, and the ledger records the cycle for replay.</p>
            <div class="readout">
              <div><span>Committed value</span><strong id="triunity-value">50.00</strong></div>
              <div><span>Cycles</span><strong id="triunity-cycle">0</strong></div>
              <div><span>Classification</span><strong>Toy model</strong></div>
            </div>
            <div class="button-row">
              <button class="button primary" id="run-triunity" type="button">Run one cycle</button>
              <button class="button" id="replay-triunity" type="button">Replay from ledger</button>
            </div>
            <div class="ledger" id="triunity-ledger" aria-live="polite"></div>
          </article>

          <article class="lab-card" id="field-lab">
            <div class="card-index">Operational · Field visualization</div>
            <h3>Two-Source Field Superposition</h3>
            <p>Visualize interference from two coherent sources. The image demonstrates wave superposition mathematics; it does not validate WFB transport or a new physical mechanism.</p>
            <div class="lab-visual"><canvas data-wave-canvas aria-label="Two-source field superposition visualization"></canvas></div>
            <div class="controls">
              <label>Separation<input id="wave-separation" type="range" min="1" max="8" step="0.5" value="4"><output id="wave-separation-output">4.0</output></label>
              <label>Coherence<input id="wave-coherence" type="range" min="0" max="1" step="0.05" value="0.85"><output id="wave-coherence-output">0.85</output></label>
              <label>Wavelength<input id="wave-length" type="range" min="18" max="70" step="1" value="38"><output id="wave-length-output">38</output></label>
            </div>
          </article>

          <article class="lab-card wide">
            <div class="card-index">Benchmark comparison · Internally benchmarked</div>
            <h3>BRMO Flash Neural — Full enwik9 Record</h3>
            <p>The verified archive reproduced the recorded baseline exactly. The chart therefore shows parity, not improvement.</p>
            <div class="bar-chart" role="img" aria-label="Bar chart comparing the 244,488,257 byte baseline and verified BRMO result, which are equal">
              <div class="bar-row"><span>Recorded baseline</span><div class="bar-track"><div class="bar-fill" style="width:100%"></div></div><strong>244,488,257 B</strong></div>
              <div class="bar-row"><span>Verified BRMO run</span><div class="bar-track"><div class="bar-fill" style="width:100%"></div></div><strong>244,488,257 B</strong></div>
              <div class="bar-row"><span>Delta</span><div class="bar-track"><div class="bar-fill" style="width:0%"></div></div><strong>+0 B</strong></div>
            </div>
            <div class="button-row"><a class="button" href="/validation-collaboration/#evidence">Open full evidence record</a></div>
          </article>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="wrap">
        {section_head("Integrated research tools", "Existing simulators and their exact status")}
        <div class="grid three">
          {card("Phase Surfing Computational Laboratory", "Operational numerical laboratory for departure-only and dual-station architectures, conservation diagnostics, gates, and range classification.", index="Operational · Numerical", href="https://phase-surfing.vercel.app", link_text="Open laboratory", badges=[maturity_badge("implementation")])}
          {card("Aeon Dawn Phase Explorer", "Operational concept explorer and calculators for a four-phase interplanetary architecture. Targets remain hypotheses.", index="Operational · Concept", href="https://aeon-dawn-ascendant-propulsion.vercel.app/", link_text="Open concept site", badges=[maturity_badge("theoretical")])}
          {card("Thoth A.I. Time Oracle", "Operational research instrument with live ecosystem data where available and modeled scores labeled as modeled.", index="Operational · Research instrument", href="https://thoth-a-i-time-oracle.vercel.app", link_text="Open instrument", badges=[maturity_badge("prototype")])}
          {card("Neural Training Visualizations", "Planned ARVE views for loss, field residuals, memory pressure, checkpoint provenance, and matched-control comparisons.", index="Under development", badges=[badge("Under development", "amber")])}
          {card("Experimental Dataset Browser", "Planned registry for datasets, licenses, hashes, splits, preprocessing, and permitted research use.", index="Under development", badges=[badge("Under development", "amber")])}
          {card("Reproduction Packets", "Planned downloadable bundles containing configuration, environment, commands, expected outputs, and known failure modes.", index="Under development", badges=[badge("Under development", "amber")])}
        </div>
      </div>
    </section>
    """
    write_page(
        "laboratory/index.html",
        layout(
            title="Experimental Research Laboratory",
            description="Interactive Axiom Zeta Research laboratory: recursive manifolds, compression, memory policy, Triunity arbitration, field superposition, benchmarks, and ARVE.",
            path="/laboratory/",
            body=body,
            current="/laboratory/",
        ),
    )


PUBLICATIONS = [
    ("Harmonium Family — Revised Whitepaper", "Whitepaper", "Materials & Energy", "2026", "Revised manuscript", "Advanced materials and energy research family, including SetSilk Bio-C concepts. Listed as a research manuscript; no peer-review status is claimed."),
    ("IFT Computing Whitepaper", "Whitepaper", "Physics & Computation", "2026", "Research manuscript", "Interplayed Field Theory as a computational research program, including architecture, experimentation, and validation requirements."),
    ("Neuro-Sim and Cogni-Sim Whitepaper", "Whitepaper", "Artificial Intelligence", "2026", "Research manuscript", "Neuromorphic and cognitive simulation research directions, prototype scope, and evaluation needs."),
    ("Phase Recursion Ontology", "Technical Manuscript", "Mathematics & Philosophy", "2026", "Book manuscript · editorial preparation", "A book-length inquiry into phase, recurrence, identity, and transformation. No publication or peer-review status is claimed."),
    ("QAGLE Formalized v1.1", "Mathematical Formalization", "Physics & Advanced Engineering", "2026", "Version 1.1 manuscript", "Formalization of Quantum Adaptive Geometric Lattice Engineering concepts, terminology, and computational diagnostics."),
    ("HRM Formal", "Mathematical Formalization", "Mathematics & Computational Science", "2026", "Formal manuscript", "Formal treatment of Helical Recursive Manifold concepts and recursive state organization."),
    ("Atlantean Algorithm — Revised Specification", "Engineering Specification", "Artificial Intelligence", "2026", "Revised specification", "Field equations, discretization, stability conditions, and falsifiable evaluation criteria for Atlantean neural research."),
    ("SFTS Research Edition 3.0", "Experimental Report", "Physics & Advanced Engineering", "2026", "Research edition", "Simulation-only stellar-field-transit research, conventional-physics reference plant, gates, diagnostics, and negative results."),
    ("Unified Scale Theory — PHC", "Technical Manuscript", "Physics & Advanced Engineering", "2026", "Research manuscript", "Scale, phase, and hierarchical physical modeling manuscript retained in the Axiom Zeta research archive."),
    ("SynaptiGel Integrated Whitepaper", "Whitepaper", "Materials & Energy", "2026", "Research manuscript", "Integrated materials research associated with the Harmonium and advanced-materials program."),
    ("Aeon Dawn Ascendant Propulsion System", "Engineering Specification", "Physics & Advanced Engineering", "2026", "Architecture document", "Four-phase interplanetary propulsion architecture, enabling technologies, targets, risks, and unresolved engineering requirements."),
    ("BRMO Flash Neural — Full enwik9 Benchmark Record", "Experimental Report", "Memory & Information Science", "2026-12-13", "Verified internal benchmark", "Full-corpus compression and decompression record: 244,488,257 bytes, 1.9559 bits per byte, SHA-256 verification passed, baseline reproduced."),
    ("Triunity and Thoth Code Audit Summary", "Experimental Report", "Artificial Intelligence", "2026-11-22", "Internal audit summary", "Line-by-line audit findings for Triunity and the three Thoth workbenches, including placeholder benchmark displays excluded from evidence."),
    ("Tera Open Science Technology Records", "Research Archive", "Materials & Energy", "2026", "Technology record reference", "Harmonium and SynaptiGel technology records are associated with Axiom Zeta’s Tera Open Science presence. This listing does not invent a profile URL or imply peer review."),
]


def build_publications() -> None:
    categories = sorted({item[1] for item in PUBLICATIONS})
    subjects = sorted({item[2] for item in PUBLICATIONS})
    category_options = "".join(f'<option value="{esc(item)}">{esc(item)}</option>' for item in categories)
    subject_options = "".join(f'<option value="{esc(item)}">{esc(item)}</option>' for item in subjects)
    cards = []
    for title, kind, subject, date, revision, summary in PUBLICATIONS:
        search = f"{title} {kind} {subject} {date} {revision} {summary}"
        cards.append(f"""
          <article class="card library-card" data-filter-card data-category="{esc(kind)}" data-maturity="{esc(subject)}" data-search="{esc(search)}">
            <div class="card-index">{esc(kind)} · {esc(subject)}</div>
            <h3>{esc(title)}</h3>
            <div class="badge-row">{badge(date)}{badge(revision, "amber")}</div>
            <p>{esc(summary)}</p>
            <p class="citation"><strong>Citation:</strong> Castro, Anthony Rene. <em>{esc(title)}</em>. Axiom Zeta Innovations LLC, {esc(date)}. Research archive record; verify revision before citing.</p>
            <p class="meta">Access: public metadata · manuscript availability varies by intellectual-property status</p>
          </article>
        """)
    body = f"""
    {page_hero("Scientific Publications", "A research library without invented credentials", "Whitepapers, mathematical formalizations, technical manuscripts, engineering specifications, presentations, experimental reports, repositories, and research archives are cataloged with dates, revision status, and citation information. Publication, peer-review, affiliation, and endorsement status are never inferred.", breadcrumb="Publications")}
    <section class="section">
      <div class="wrap" data-filter-root>
        <div class="search-panel">
          <div><label for="publication-search">Search library</label><input id="publication-search" type="search" data-filter-search placeholder="Search title, subject, or keyword"></div>
          <div><label for="publication-category">Publication type</label><select id="publication-category" data-filter-category><option value="all">All types</option>{category_options}</select></div>
          <div><label for="publication-subject">Research subject</label><select id="publication-subject" data-filter-maturity><option value="all">All subjects</option>{subject_options}</select></div>
        </div>
        <p class="result-count" data-filter-count></p>
        <div class="grid two">{''.join(cards)}</div>
      </div>
    </section>
    <section class="section">
      <div class="wrap split">
        <div>
          <p class="kicker">Access and intellectual property</p>
          <h2>Public research, protected implementation</h2>
          <p>Public metadata and selected research outputs remain accessible. Confidential intellectual property, proprietary implementation details, private datasets, and unreleased manuscripts are not exposed merely because a title is cataloged.</p>
        </div>
        <div class="panel">
          <h3>Catalog rules</h3>
          <ul class="clean-list">
            <li>No invented publications or repository addresses.</li>
            <li>No invented academic affiliations.</li>
            <li>No peer-review claim without a verifiable record.</li>
            <li>Revision status is shown beside every record.</li>
            <li>Tera Open Science is referenced only where a legitimate record exists.</li>
            <li>Citation metadata identifies the archive record and date.</li>
          </ul>
        </div>
      </div>
    </section>
    """
    write_page(
        "publications/index.html",
        layout(
            title="Scientific Publications",
            description="Searchable Axiom Zeta Research library of whitepapers, formalizations, manuscripts, specifications, experimental reports, and research archives.",
            path="/publications/",
            body=body,
            current="/publications/",
            schema_type="CollectionPage",
        ),
    )


REPOSITORIES = [
    ("triunity-collaborators", "Research Portal", "implementation", "public", "https://github.com/anthonyrenecastro-create/triunity-collaborators", "Source repository for this Axiom Zeta Research portal and the preserved Triunity research record.", "AGPL-3.0"),
    ("thoth-crypto-prophet", "Artificial Intelligence", "prototype", "public", "https://github.com/anthonyrenecastro-create/thoth-crypto-prophet", "Crypto market-intelligence research workbench. Heuristic mechanisms, live data paths, backtest auditor, and explicit limitations.", "AGPL-3.0"),
    ("thoth-a.i.-time-oracle", "Artificial Intelligence", "prototype", "public", "https://github.com/anthonyrenecastro-create/thoth-a.i.-time-oracle", "AI-ecosystem digital-twin research instrument with live and modeled data clearly distinguished.", "AGPL-3.0"),
    ("thoth-weather-oracle", "Artificial Intelligence", "prototype", "public", "https://github.com/anthonyrenecastro-create/thoth-weather-oracle", "Severe-weather HRM workbench with scripted storm scenario, live alert paths, ledger, and replay.", "AGPL-3.0"),
    ("EVIE-AZ-LLM", "Artificial Intelligence", "prototype", "public", "https://github.com/anthonyrenecastro-create/EVIE-AZ-LLM", "Independently trainable, locally operated EVIE language-model research with pVRAM-T3n memory optimization.", "See repository"),
    ("E.V.I.E.-NE", "Artificial Intelligence", "prototype", "public", "https://github.com/anthonyrenecastro-create/E.V.I.E.-NE", "EVIE Neuromorphic Edge: Transformer modeling, field-modulated spiking networks, adaptive state, and pVRAM.", "See repository"),
    ("hrmit-equalibra", "Artificial Intelligence", "prototype", "public", "https://github.com/anthonyrenecastro-create/hrmit-equalibra", "AZ-LLM / HRMIT-FD sovereign AI research platform and early-stage scientific validation work.", "See repository"),
    ("BMRO-Flash-Neural", "Memory & Information Science", "benchmarked", "public", "https://github.com/anthonyrenecastro-create/BMRO-Flash-Neural", "BRMO Flash Extreme / Apex90 compression research and verified full enwik9 benchmark record.", "See repository"),
    ("BMRO-Hybrid-NNNC", "Memory & Information Science", "implementation", "public", "https://github.com/anthonyrenecastro-create/BMRO-Hybrid-NNNC", "Resource-efficient hybrid lossless compression research using BRMO Apex90 native infrastructure.", "See repository"),
    ("BRMO-Apex90-EVIE-Atlantean-Compression-Intelligence", "Memory & Information Science", "implementation", "public", "https://github.com/anthonyrenecastro-create/BRMO-Apex90-EVIE-Atlantean-Compression-Intelligence", "Compression intelligence research unifying EVIE, Atlantean, pVRAM, HRM, and Hieromathematics concepts.", "See repository"),
    ("BRMO-EVIE-Atlantean-Hybrid", "Memory & Information Science", "prototype", "private", "", "Unified hybrid architecture inheriting BRMO Flash Neural and EVIE-CE research. Private repository; no public link.", "Private"),
    ("BRMO-Nexus", "Memory & Information Science", "prototype", "private", "", "Adaptive storage and resource-optimization research. Private repository; no public link.", "Private"),
    ("ift-experiment-lab", "Physics & Advanced Engineering", "implementation", "public", "https://github.com/anthonyrenecastro-create/ift-experiment-lab", "Interplayed Field Theory experiment laboratory.", "AGPL-3.0"),
    ("IFT-Quantum-M", "Physics & Advanced Engineering", "implementation", "public", "https://github.com/anthonyrenecastro-create/IFT-Quantum-M", "Interactive quantum-manifold, Lorenz chaos, and topological data-analysis research application.", "AGPL-3.0"),
    ("ift-morphofield-computing", "Physics & Advanced Engineering", "implementation", "public", "https://github.com/anthonyrenecastro-create/ift-morphofield-computing", "Experimental morphofield computing based on Interplayed Field Theory.", "AGPL-3.0"),
    ("ift-quantum-circuit-experiment", "Physics & Advanced Engineering", "implementation", "public", "https://github.com/anthonyrenecastro-create/ift-quantum-circuit-experiment", "Quantum-circuit experiment using the Interplayed Field Theory framework.", "AGPL-3.0"),
    ("aeon-dawn-ascendant-propulsion", "Physics & Advanced Engineering", "theoretical", "public", "https://github.com/anthonyrenecastro-create/aeon-dawn-ascendant-propulsion", "Aeon Dawn Ascendant propulsion architecture concept site and calculators.", "See repository"),
    ("phase-surfing", "Physics & Advanced Engineering", "implementation", "private", "", "Phase Surfing Computational Laboratory source. Private repository; public numerical laboratory is linked from the Physics division.", "Private"),
    ("phase-recursion-ontology-sight", "Mathematics & Computational Science", "theoretical", "public", "https://github.com/anthonyrenecastro-create/phase-recursion-ontology-sight", "Public site associated with the Phase Recursion Ontology manuscript.", "AGPL-3.0"),
    ("triunity-intelligence", "Artificial Intelligence", "implementation", "public", "https://github.com/anthonyrenecastro-create/triunity-intelligence", "Triunity governed intelligence research codebase.", "AGPL-3.0"),
]


def build_repositories() -> None:
    categories = sorted({item[1] for item in REPOSITORIES})
    category_options = "".join(f'<option value="{esc(item)}">{esc(item)}</option>' for item in categories)
    maturity_options = "".join(f'<option value="{key}">{esc(label)}</option>' for key, label in MATURITY.items())
    cards = []
    for name, category, maturity, visibility, url, summary, license_name in REPOSITORIES:
        link = f'<a class="card-link" href="{esc(url)}" rel="noopener">Open public repository →</a>' if url else '<p class="small">Private research repository — listed for program completeness without a public source link.</p>'
        search = f"{name} {category} {MATURITY[maturity]} {visibility} {summary} {license_name}"
        cards.append(f"""
          <article class="card library-card" data-filter-card data-category="{esc(category)}" data-maturity="{esc(maturity)}" data-search="{esc(search)}">
            <div class="card-index">{esc(category)} · {esc(visibility)}</div>
            <h3>{esc(name)}</h3>
            <div class="badge-row">{maturity_badge(maturity)}{badge(license_name)}</div>
            <p>{esc(summary)}</p>
            {link}
            <p class="meta">Repository identity verified against GitHub on {UPDATED}</p>
          </article>
        """)
    body = f"""
    {page_hero("Research Repositories", "Public code, private research, and no invented addresses", "Repository records distinguish public source, private research, license status, and maturity. A repository link demonstrates availability of code; it does not by itself validate the scientific claims inside it.", breadcrumb="Research Repositories")}
    <section class="section">
      <div class="wrap" data-filter-root>
        <div class="search-panel">
          <div><label for="repository-search">Search repositories</label><input id="repository-search" type="search" data-filter-search placeholder="Search name, program, or keyword"></div>
          <div><label for="repository-category">Research division</label><select id="repository-category" data-filter-category><option value="all">All divisions</option>{category_options}</select></div>
          <div><label for="repository-maturity">Maturity</label><select id="repository-maturity" data-filter-maturity><option value="all">All maturity classes</option>{maturity_options}</select></div>
        </div>
        <p class="result-count" data-filter-count></p>
        <div class="grid two">{''.join(cards)}</div>
      </div>
    </section>
    <section class="section">
      <div class="wrap split">
        <div>
          <p class="kicker">Open science and intellectual property</p>
          <h2>Accessibility does not require giving everything away</h2>
          <p>Open-source research is a contribution to scientific advancement, not the company’s sole identity and not a substitute for intellectual-property protection. Public repositories carry their own licenses; private or unlicensed research remains protected.</p>
        </div>
        <div class="panel">
          <h3>Repository record standard</h3>
          <ul class="clean-list">
            <li>Exact repository name and visibility.</li>
            <li>License shown only when verified or deferred to the repository.</li>
            <li>Private repositories listed without public links.</li>
            <li>Maturity classification independent of code availability.</li>
            <li>Benchmark claims linked to evidence records, not repository marketing.</li>
          </ul>
        </div>
      </div>
    </section>
    """
    write_page(
        "repositories/index.html",
        layout(
            title="Research Repositories",
            description="Searchable Axiom Zeta Research repository index with public and private status, licenses, divisions, and maturity classifications.",
            path="/repositories/",
            body=body,
            current="/repositories/",
            schema_type="CollectionPage",
        ),
    )



EVIDENCE = [
    {
        "title": "BRMO Flash Neural — Full enwik9 Benchmark",
        "category": "Memory & Information Science",
        "maturity": "benchmarked",
        "objective": "Measure lossless compression of the complete 1,000,000,000-byte enwik9 corpus and verify exact reconstruction.",
        "hypothesis": "The shipped Apex90 v2 mixed3+match configuration would reproduce or improve the recorded 244,488,257-byte baseline.",
        "methodology": "Build the native C++17 engine, run a 10 MB sanity round-trip, compress the full corpus on CPU, decompress the archive, and compare SHA-256 and byte identity.",
        "configuration": "Google Colab CPU runtime, 2 cores, 12 GB RAM; Apex90 v2 mixed3+match; neural-coded calls recorded as 0.",
        "baseline": "244,488,257 bytes.",
        "results": "244,488,257 bytes; 1.9559 bits per byte; compression 4,017 seconds; decompression 1,340 seconds; delta versus baseline +0 bytes.",
        "compute": "CPU only. No GPU or neural training path was used in the verified run.",
        "verification": "10 MB sanity window compressed to 2,967,844 bytes with decompression, SHA-256, and cmp passing; full archive decompression restored 1,000,000,000 bytes with SHA-256 verification.",
        "limitations": "Internal benchmark, not independent reproduction. The result reproduced rather than beat the baseline. Notebook cell outputs may not have persisted in Drive, so the recorded benchmark report is the durable record.",
        "reproduction": "Use the public BMRO-Flash-Neural repository, build the native engine, obtain enwik9, run the documented compression and decompression commands, and compare archive size and SHA-256.",
        "associated": "BMRO-Flash-Neural repository; BRMO Flash Neural benchmark report dated 2026-12-13.",
    },
    {
        "title": "EVIE AZ-LLM — Control, Bounded Training, and 2.49B Mechanics",
        "category": "Artificial Intelligence",
        "maturity": "prototype",
        "objective": "Establish whether EVIE architecture components can be implemented, trained in bounded form, and evaluated against a conventional Transformer control.",
        "hypothesis": "Recursive and field-residual mechanisms may improve learning or resource efficiency, but must earn promotion through matched-control evidence.",
        "methodology": "Implement a Transformer control, run bounded CPU training and held-out evaluation, test field-residual mechanics, and verify checkpoint resume and parameter counts.",
        "configuration": "10.7M-parameter research Transformer; bounded WikiText-2 CPU run; separate 2.49B field-residual configuration defined with 22 blocks, width 3072, 24 heads, and 1024 byte-token context.",
        "baseline": "Conventional Transformer control and untrained or smaller-model mechanics checks.",
        "results": "Control implemented; early samples word-like rather than coherent; 73 CPU mechanics tests recorded for the 2.49B preview; small-model validation NLL moved from 5.57565 to 5.18271 in a mechanics check.",
        "compute": "CPU for bounded runs. Full 2.49B pilot requires a BF16-capable 80 GB-class GPU with roughly 70 GiB free.",
        "verification": "Unit tests, parameter-count verification, checkpoint-resume checks, and held-out evaluation boundaries.",
        "limitations": "No full 2.5B training. No coherent-language, capability, or superiority claim. GPU throughput, memory, and parity remain unverified.",
        "reproduction": "Use the EVIE-AZ-LLM and hrmit-equalibra research records, run the documented CPU tests, and compare any experimental path against the Transformer control at matched compute.",
        "associated": "EVIE-AZ-LLM repository; hrmit-equalibra repository; Atlantean Algorithm revised specification.",
    },
    {
        "title": "pVRAM v0.2.0 — Memory Policy Evaluation",
        "category": "Memory & Information Science",
        "maturity": "benchmarked",
        "objective": "Determine whether predictive T3n memory policy should replace LRU as the default pVRAM policy.",
        "hypothesis": "Predictive retention could improve hit rate or resource efficiency across representative workloads.",
        "methodology": "Reproduce the supplied test suite and benchmark workloads, compare policy selection, and retain LRU unless evidence supports promotion.",
        "configuration": "BRMO-pVRAM v0.2.0 adopted as source of record; multi-seed benchmark review; T3n fields advisory or shadow-mode.",
        "baseline": "LRU policy.",
        "results": "37 tests passed and 1 CUDA-dependent test skipped. Supplied benchmark selected LRU in 4 of 5 workloads; BRMO phase policy led only on the MoE-proxy workload.",
        "compute": "CPU test environment with one CUDA-dependent skip.",
        "verification": "Reproduced tests and benchmark selection recorded in project decisions.",
        "limitations": "Internal evaluation. Historical v5.0 source was not recovered; v0.2.0 closes the gap by substitution, not by proving completeness of the historical framework.",
        "reproduction": "Run the pVRAM test suite and replay benchmark from the adopted v0.2.0 package or integrated research tree.",
        "associated": "BRMO-pVRAM v0.2.0; AZ-LLM decision record D21.",
    },
    {
        "title": "Phase Surfing — Range Classification and VAL-08",
        "category": "Physics & Advanced Engineering",
        "maturity": "implementation",
        "objective": "Characterize numerical displacement, controlled arrival, qualified range, and physical validation without collapsing distinct quantities.",
        "hypothesis": "Field-coordinated mechanisms might extend controlled arrival beyond conventional baselines under matched energy and conservation accounting.",
        "methodology": "Run departure-only and dual-station simulations, ablations, matched-energy variants, convergence studies, gate scans, and mechanism diagnostics.",
        "configuration": "Anchor conditions include 1,888.6 kg payload, 10 MW, and 20 seconds in the recorded characterization; inert payload moves continuously through ordinary 3D space.",
        "baseline": "Conventional, randomized, quasistatic, propagating-EM, plasma, and dual-station capture configurations.",
        "results": "Maximum simulated displacement 52.948 m; maximum controlled numerical arrival 2.274 m; fully qualified numerical range 0 m; physically validated range 0 m. No matched-energy WFB advantage was demonstrated.",
        "compute": "Computational laboratory with versioned simulation campaigns and preserved failed or non-converged runs.",
        "verification": "Timestep and spatial convergence checks, ablation, energy and momentum diagnostics, gate scans, and independent classification logic.",
        "limitations": "VAL-08 remains failed under the default ion model. Boundary discontinuity and trapped macro-particle estimator effects constrain interpretation. TFSR oscillatory-state hypothesis remains untested by the software.",
        "reproduction": "Use the Phase Surfing Computational Laboratory, select the recorded anchor configuration, inspect gate outputs, and compare all four range classifications.",
        "associated": "Phase Surfing Laboratory v3.5.0; WFB trajectory mechanism diagnostic; range characterization report.",
    },
    {
        "title": "SFTS / CRP — Controller Qualification Campaigns",
        "category": "Physics & Advanced Engineering",
        "maturity": "implementation",
        "objective": "Test whether Chaos Reduction Process controllers outperform conventional control under simulation-only protocols.",
        "hypothesis": "CRP might improve stability, arrival, or robustness in coupled field-matter simulations.",
        "methodology": "Compare CRP with fixed-gain and conventional controllers across gated campaigns, conservation diagnostics, ablations, and failure logs.",
        "configuration": "SFTS-0 and SFTS-0.2 simulation laboratories; conventional physics reference plant; physical gates disabled without measurement records.",
        "baseline": "Fixed-gain and conventional controllers.",
        "results": "No reproducible advantage beyond conventional models was demonstrated in the central recorded campaigns. E18 initially failed its frozen tolerance and was later evaluated under a revised protocol with the weaker test explicitly recorded.",
        "compute": "Simulation only; no hardware claim.",
        "verification": "Equation registry, conservation reports, campaign tests, failure log, and protocol versioning.",
        "limitations": "Simulation results do not validate stellar-field transit or physical propulsion. Protocol revision weakens the E18 test and is labeled accordingly.",
        "reproduction": "Run the versioned SFTS campaign corresponding to the cited protocol and compare controller outcomes without altering frozen tolerances.",
        "associated": "SFTS Research Edition 3.0; QAGLE Formalized v1.1; CRP reproducibility packages.",
    },
    {
        "title": "Triunity and Thoth — Runtime Audit",
        "category": "Artificial Intelligence",
        "maturity": "prototype",
        "objective": "Determine what the Triunity substrate and Thoth workbenches actually implement, what remains heuristic or scripted, and which displayed metrics are not evidence.",
        "hypothesis": "A shared propose–arbitrate–commit–ledger–replay substrate can support inspectable multi-mechanism research instruments.",
        "methodology": "Line-by-line code audit of Crypto Prophet, AI Time Oracle, and Thoth Weather Oracle; inspection of data paths, mechanisms, tests, deployment state, and benchmark displays.",
        "configuration": "November 22, 2026 audit; four additional projects described from December 2026 documentation.",
        "baseline": "Repository documentation and in-application claims compared with source behavior.",
        "results": "Runtime loops, arbitration, ledger, replay, and selected live data paths are real. Predictive models are not trained or validated; several benchmark figures are placeholder constants and are excluded from evidence.",
        "compute": "Local research workbenches; deployment status varies by system.",
        "verification": "Source inspection, test counts where present, feed-by-feed status classification, and explicit real-versus-not-yet records.",
        "limitations": "No forecast skill, trading advantage, weather accuracy, or AI-ecosystem prediction has been established.",
        "reproduction": "Inspect the public Thoth repositories, run each workbench locally, trace mechanism proposals through arbitration and ledger replay, and compare displayed metrics with source constants.",
        "associated": "Triunity research record; Thoth public repositories; November 2026 audit summary.",
    },
    {
        "title": "IFT Braket Mirror Circuits",
        "category": "Physics & Advanced Engineering",
        "maturity": "prototype",
        "objective": "Verify that the IFT research stack can submit and execute bounded quantum circuits through a real quantum-computing service.",
        "hypothesis": "Mirror circuits can validate circuit construction, submission, execution, and result handling before more complex experiments.",
        "methodology": "Submit real four-qubit mirror circuits through Amazon Braket DM1 and inspect returned results.",
        "configuration": "Four-qubit mirror circuits; Braket DM1 device simulator path.",
        "baseline": "Expected mirror-circuit identity behavior.",
        "results": "Real circuit execution path operated through the research stack.",
        "compute": "Cloud quantum-service execution; bounded circuit size.",
        "verification": "Service-returned job results and dashboard integration.",
        "limitations": "Circuit execution does not validate Interplayed Field Theory as a physical theory. The public submission endpoint requires authentication and throttling before broader exposure.",
        "reproduction": "Use the IFT experiment-lab code with appropriate Braket credentials, submit the mirror circuit, and compare the returned distribution with the expected identity result.",
        "associated": "ift-experiment-lab repository; IFT Quantum-M research application.",
    },
]


def build_validation() -> None:
    categories = sorted({item["category"] for item in EVIDENCE})
    category_options = "".join(f'<option value="{esc(item)}">{esc(item)}</option>' for item in categories)
    maturity_options = "".join(f'<option value="{key}">{esc(label)}</option>' for key, label in MATURITY.items())
    records = []
    fields = [
        ("Research objective", "objective"),
        ("Hypothesis", "hypothesis"),
        ("Methodology", "methodology"),
        ("Experimental configuration", "configuration"),
        ("Baseline comparison", "baseline"),
        ("Results", "results"),
        ("Computational requirements", "compute"),
        ("Verification methodology", "verification"),
        ("Limitations", "limitations"),
        ("Reproduction instructions", "reproduction"),
        ("Associated publications & repositories", "associated"),
    ]
    for item in EVIDENCE:
        details = "".join(
            f'<div class="evidence-item"><dt>{esc(label)}</dt><dd>{esc(item[key])}</dd></div>'
            for label, key in fields
        )
        search = " ".join(str(value) for value in item.values())
        records.append(f"""
          <details class="evidence" data-filter-card data-category="{esc(item['category'])}" data-maturity="{esc(item['maturity'])}" data-search="{esc(search)}">
            <summary>
              <div>
                <div class="card-index">{esc(item['category'])}</div>
                <h3>{esc(item['title'])}</h3>
                <div class="badge-row">{maturity_badge(item['maturity'])}</div>
              </div>
            </summary>
            <div class="evidence-body"><dl class="evidence-grid">{details}</dl></div>
          </details>
        """)
    body = f"""
    {page_hero("Validation & Collaboration", "Credibility is earned through evidence", "The Scientific Evidence and Validation Center records objectives, hypotheses, methods, configurations, baselines, results, computational requirements, verification, limitations, reproduction instructions, and associated publications or repositories.", breadcrumb="Validation & Collaboration")}
    <section class="section">
      <div class="wrap">
        {section_head("Research maturity classifications", "Only classifications supported by evidence are assigned")}
        <div class="maturity-scale">
          <div class="maturity-step"><span>01</span><strong>Theoretical Framework</strong><p>Formal idea, manuscript, or hypothesis.</p></div>
          <div class="maturity-step"><span>02</span><strong>Computational Implementation</strong><p>Executable model or research software.</p></div>
          <div class="maturity-step"><span>03</span><strong>Experimental Prototype</strong><p>Integrated system under bounded conditions.</p></div>
          <div class="maturity-step"><span>04</span><strong>Internally Benchmarked</strong><p>Measured against a stated baseline.</p></div>
          <div class="maturity-step"><span>05</span><strong>Independently Reproduced</strong><p>External replication of the result.</p></div>
          <div class="maturity-step"><span>06</span><strong>Physically Validated</strong><p>Controlled measurement of the phenomenon.</p></div>
        </div>
        <div class="callout"><p><strong>Current record:</strong> no Axiom Zeta speculative physical mechanism is classified as physically validated on this site, and no internal benchmark is relabeled as independent reproduction.</p></div>
      </div>
    </section>

    <section class="section" id="evidence">
      <div class="wrap" data-filter-root>
        {section_head("Evidence database", "Searchable experiment and audit records")}
        <div class="search-panel">
          <div><label for="evidence-search">Search evidence</label><input id="evidence-search" type="search" data-filter-search placeholder="Search objective, method, result, or limitation"></div>
          <div><label for="evidence-category">Research division</label><select id="evidence-category" data-filter-category><option value="all">All divisions</option>{category_options}</select></div>
          <div><label for="evidence-maturity">Maturity</label><select id="evidence-maturity" data-filter-maturity><option value="all">All maturity classes</option>{maturity_options}</select></div>
        </div>
        <p class="result-count" data-filter-count></p>
        {''.join(records)}
      </div>
    </section>

    <section class="section" id="open-validation">
      <div class="wrap">
        {section_head("Competition research tracks", "External benchmarks without implied endorsement")}
        <div class="grid two">
          <article class="card">
            <div class="card-index">Hutter Prize initiative</div>
            <h3>Large-corpus compression research</h3>
            <div class="badge-row">{maturity_badge("benchmarked")}</div>
            <p>BRMO Flash Neural has completed a verified full enwik9 benchmark at <strong>244,488,257 bytes</strong>, exactly reproducing the recorded baseline. Future work must improve archive size while accounting for decoder, model, time, memory, and exact reconstruction.</p>
            <p class="small">This section records research progress only. It does not imply Hutter Prize success, ranking, acceptance, or endorsement.</p>
          </article>
          <article class="card">
            <div class="card-index">Microsoft Imagine Cup initiative</div>
            <h3>Student and early-career innovation pathway</h3>
            <div class="badge-row">{badge("Initiative under development", "amber")}</div>
            <p>Axiom Zeta is organizing research concepts, prototypes, and validation materials that could support future Imagine Cup participation, particularly around accessible intelligent computing, memory efficiency, and scientific tooling.</p>
            <p class="small">No competition entry, advancement, award, partnership, or Microsoft endorsement is claimed.</p>
          </article>
        </div>
      </div>
    </section>

    <section class="section" id="collaboration">
      <div class="wrap split">
        <div>
          <p class="kicker">Institutional collaboration</p>
          <h2>Independent development. Open evaluation.</h2>
          <p>Axiom Zeta Innovations independently develops its technologies. Institutional collaboration is welcomed, but it is not a prerequisite for continued development. Universities and external research institutions are invited to test, criticize, replicate, and extend the work under clear scientific and intellectual-property terms.</p>
          <div class="button-row">
            <a class="button primary" href="{CORPORATE}/">Start through the corporate website</a>
            <a class="button" href="/repositories/">Inspect public repositories</a>
          </div>
        </div>
        <div class="panel">
          <h3>Qualified researchers are invited to participate in</h3>
          <ul class="clean-list">
            <li>Independent replication</li>
            <li>Mathematical evaluation</li>
            <li>Comparative benchmarking</li>
            <li>Peer review</li>
            <li>Scientific discourse</li>
            <li>Specialized experimentation</li>
            <li>Joint publications</li>
            <li>Interdisciplinary research</li>
          </ul>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="wrap">
        <p class="quote">“Bring a replication, a counterexample, a benchmark, or a hard question. <em>Evidence is the invitation.</em>”</p>
      </div>
    </section>
    """
    write_page(
        "validation-collaboration/index.html",
        layout(
            title="Validation & Collaboration",
            description="Axiom Zeta Scientific Evidence and Validation Center: experiment records, maturity classifications, Hutter Prize and Imagine Cup research tracks, and institutional collaboration.",
            path="/validation-collaboration/",
            body=body,
            current="/validation-collaboration/",
            schema_type="CollectionPage",
        ),
    )


def build_triunity() -> None:
    body = f"""
    {page_hero("Preserved research program", "Triunity Intelligence & the Thoth Workbenches", "The former homepage is preserved here as an audited research record. Triunity is a governed architecture for multi-tool AI; the Thoth systems are HRM research workbenches sharing a propose–arbitrate–commit–ledger–replay substrate. None is represented as a validated predictive product.", breadcrumb="Research / Triunity", badges=[maturity_badge("prototype"), badge("Audit preserved", "emerald")])}
    <section class="section" id="triunity">
      <div class="wrap">
        <div class="grid four">
          <article class="card"><div class="card-index">Connector research</div><h3>27 connectors</h3><p>Recorded across nine categories of tools and data in the November 2026 status record.</p></article>
          <article class="card"><div class="card-index">Workbenches</div><h3>3 systems</h3><p>Crypto Prophet, AI Time Oracle, and Thoth Weather Oracle share one arbitration substrate.</p></article>
          <article class="card"><div class="card-index">Shared substrate</div><h3>1 engine</h3><p>The architecture is the research asset; domains are its proving grounds.</p></article>
          <article class="card"><div class="card-index">Open validation</div><h3>Stages 4–10</h3><p>Calibration, probabilistic forecasting, attribution, learning, live data, analyst tools, and validation remain open.</p></article>
        </div>
      </div>
    </section>
    <section class="section">
      <div class="wrap split">
        <div>
          <p class="kicker">Triunity Intelligence</p>
          <h2>Governed cognitive architecture for multi-tool AI</h2>
          <p>Many specialized tools and models work under rules that keep output inspectable, evidence traceable, and consequential action answerable to a human.</p>
          <ul class="clean-list">
            <li><strong>Evidence provenance</strong> — claims carry sources, tool calls, and intermediate steps.</li>
            <li><strong>Calibration ledger</strong> — predictions and judgments are recorded for later scoring.</li>
            <li><strong>Confirmation-gated action</strong> — the system proposes; a human authorizes consequential action.</li>
          </ul>
        </div>
        <div class="panel">
          <h3>Status boundary</h3>
          <p>The November 2026 record describes authenticated sessions, connector access, and a working integration surface. It does not establish predictive validity, autonomous reliability, or production readiness for every connected tool.</p>
          <div class="badge-row">{maturity_badge("prototype")}</div>
        </div>
      </div>
    </section>
    <section class="section" id="systems">
      <div class="wrap">
        {section_head("Three workbenches, one substrate", "What is real, and what is not yet established")}
        <div class="grid three">
          <article class="card">
            <div class="card-index">Thoth · Markets</div><h3>Crypto Prophet</h3>
            <div class="badge-row">{badge("Live Coinbase data")}{badge("Heuristics, untrained", "amber")}{badge("9/9 tests")}</div>
            <p>A market-intelligence research workbench over real Coinbase data, with seven mechanisms, arbitration, ledger records, and a friction-modeled backtest auditor.</p>
            <ul class="clean-list">
              <li>Real indicators and selected live feeds.</li>
              <li>No trained predictive model.</li>
              <li>Backtests show no evidence of beating buy-and-hold or random walk after frictions.</li>
              <li>Research instrument, not a trading system.</li>
            </ul>
            <a class="card-link" href="https://github.com/anthonyrenecastro-create/thoth-crypto-prophet" rel="noopener">Public repository →</a>
          </article>
          <article class="card">
            <div class="card-index">Thoth · AI Ecosystem</div><h3>AI Time Oracle</h3>
            <div class="badge-row">{badge("Real runtime")}{badge("Synthetic + live data")}{badge("Modeled scores labeled", "amber")}</div>
            <p>An interactive digital-twin research instrument for AI-ecosystem dynamics. It does not predict time, dates, or real-world AI development as an oracle.</p>
            <ul class="clean-list">
              <li>Mechanism routing, arbitration, memory consolidation, telemetry, and replay.</li>
              <li>Live catalog data where available; modeled values remain labeled.</li>
              <li>Placeholder precision and determinism figures are excluded from evidence.</li>
            </ul>
            <a class="card-link" href="https://github.com/anthonyrenecastro-create/thoth-a.i.-time-oracle" rel="noopener">Public repository →</a>
          </article>
          <article class="card">
            <div class="card-index">Thoth · Severe Weather</div><h3>Thoth Weather Oracle</h3>
            <div class="badge-row">{badge("Real runtime")}{badge("Scripted Milton scenario", "amber")}{badge("Live NWS alerts")}</div>
            <p>An HRM workbench running a scripted Hurricane Milton scenario through simulation, ledger, and replay. It is not a live weather predictor.</p>
            <ul class="clean-list">
              <li>NWS alerts and Open-Meteo proxy paths are genuinely live.</li>
              <li>Live data does not yet steer the scripted simulation.</li>
              <li>No forecast skill has been measured.</li>
            </ul>
            <a class="card-link" href="https://github.com/anthonyrenecastro-create/thoth-weather-oracle" rel="noopener">Public repository →</a>
          </article>
        </div>
      </div>
    </section>
    <section class="section" id="more-projects">
      <div class="wrap">
        {section_head("Additional preserved projects", "Described from their own documentation")}
        <div class="grid two">
          <article class="card"><div class="card-index">Local command hub</div><h3>Quadra Seer Governing Sanctum</h3><p>A local-first AI command hub with React frontend, Atlantean backend, Redis-backed memory, provider-independent Agent Bus, local Ollama or optional Gemini, and compute-gated symbolic governance.</p><ul class="clean-list"><li>31 recorded tests pass.</li><li>Governance is off by default.</li><li>Live inference and visual browser behavior were not fully verified in the recorded workspace check.</li></ul></article>
          <article class="card"><div class="card-index">Language-model research</div><h3>EVIE AZ-LLM</h3><p>A 2.49B-parameter field-residual architecture is defined and mechanics-tested. No full 2.5B training has been performed.</p><ul class="clean-list"><li>73 CPU tests recorded; 3 environment-dependent skips.</li><li>Small-model NLL movement is a mechanics check, not capability evidence.</li><li>GPU fit, throughput, and parity remain unverified.</li></ul></article>
          <article class="card"><div class="card-index">Desktop research system</div><h3>Aegis Desk MT5</h3><p>A Windows desktop copilot and execution-control research system. The recorded v3.0.3 checkpoint is read-only and cannot submit or close orders.</p><ul class="clean-list"><li>Persistent connectivity and worker isolation are built.</li><li>Execution gateway is gated and disabled in the checkpoint.</li><li>No profit or live-readiness claim is made.</li></ul></article>
          <article class="card"><div class="card-index">Sovereign intelligence</div><h3>hrmit-equalibra</h3><p>A research platform for independently trainable language models, Transformer controls, HRMIT field dynamics, Triunity/MCAL orchestration, persistent memory, and local-first storage.</p><ul class="clean-list"><li>Gate-based acceptance contract.</li><li>Experimental architecture remains unproven.</li><li>Nothing is represented as production-ready.</li></ul></article>
        </div>
      </div>
    </section>
    <section class="section" id="architecture">
      <div class="wrap split">
        <div>
          <p class="kicker">Shared architecture</p>
          <h2>Propose. Arbitrate. Commit. Ledger. Replay.</h2>
          <p>Independent mechanisms examine state and propose transitions with confidence. Disagreement is recorded rather than averaged away silently. One state is committed, the ledger preserves the basis for the decision, and replay reproduces the run.</p>
          <div class="button-row"><a class="button primary" href="/laboratory/#triunity-lab">Run the miniature laboratory model</a></div>
        </div>
        <div class="panel">
          <h3>Open validation stages</h3>
          <ul class="clean-list">
            <li><strong>Stage 4</strong> — Historical calibration</li>
            <li><strong>Stage 5</strong> — Probabilistic forecasting</li>
            <li><strong>Stage 6</strong> — Consequence attribution</li>
            <li><strong>Stage 7</strong> — Adaptive learning</li>
            <li><strong>Stage 8</strong> — Live data integration</li>
            <li><strong>Stage 9</strong> — Analyst interface</li>
            <li><strong>Stage 10</strong> — Validation suite</li>
          </ul>
        </div>
      </div>
    </section>
    """
    write_page(
        "research/triunity/index.html",
        layout(
            title="Triunity Intelligence & Thoth Workbenches",
            description="Preserved audited research record for Triunity Intelligence, Crypto Prophet, AI Time Oracle, Thoth Weather Oracle, Quadra Seer, EVIE AZ-LLM, Aegis Desk, and hrmit-equalibra.",
            path="/research/triunity/",
            body=body,
            current="/research/",
            schema_type="TechArticle",
        ),
    )



def build_support_files() -> None:
    body = f"""
    {page_hero("404 · Research route not found", "This path has not been formalized", "The requested page does not exist in the Axiom Zeta Research portal. Return to the research overview or enter the experimental laboratory.", breadcrumb="Not found")}
    <section class="section compact">
      <div class="wrap button-row">
        <a class="button primary" href="/research/">Research overview</a>
        <a class="button" href="/laboratory/">Experimental laboratory</a>
        <a class="button" href="/">Axiom Zeta Research home</a>
      </div>
    </section>
    """
    write_page(
        "404.html",
        layout(
            title="Page Not Found",
            description="The requested Axiom Zeta Research page could not be found.",
            path="/404.html",
            body=body,
        ),
    )

    routes = [
        "/",
        "/research/",
        "/research/triunity/",
        "/mathematics/",
        *[f"/mathematics/{item['slug']}/" for item in FRAMEWORKS],
        "/artificial-intelligence/",
        "/memory-information/",
        "/physics-engineering/",
        "/laboratory/",
        "/publications/",
        "/repositories/",
        "/validation-collaboration/",
    ]
    sitemap = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for route in routes:
        priority = "1.0" if route == "/" else "0.8"
        sitemap.append(
            f"  <url><loc>{BASE}{route}</loc><lastmod>{UPDATED}</lastmod><changefreq>monthly</changefreq><priority>{priority}</priority></url>"
        )
    sitemap.append("</urlset>")
    (ROOT / "sitemap.xml").write_text("\n".join(sitemap) + "\n", encoding="utf-8")
    (ROOT / "robots.txt").write_text(
        f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n",
        encoding="utf-8",
    )
    manifest = {
        "name": "Axiom Zeta Research",
        "short_name": "AZ Research",
        "description": "Scientific research and experimental engineering portal of Axiom Zeta Innovations.",
        "start_url": "/",
        "display": "standalone",
        "background_color": "#05080d",
        "theme_color": "#05080d",
        "icons": [
            {
                "src": "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Ccircle cx='32' cy='32' r='29' fill='%2307111f' stroke='%2343e6b0'/%3E%3Ctext x='32' y='43' text-anchor='middle' font-family='Georgia' font-size='34' fill='%2343e6b0'%3E%CE%B6%3C/text%3E%3C/svg%3E",
                "sizes": "any",
                "type": "image/svg+xml",
            }
        ],
    }
    (ROOT / "site.webmanifest").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")


def main() -> None:
    build_home()
    build_research_overview()
    build_mathematics()
    build_ai()
    build_memory()
    build_physics()
    build_laboratory()
    build_publications()
    build_repositories()
    build_validation()
    build_triunity()
    build_support_files()
    print("Axiom Zeta Research static site generated.")


if __name__ == "__main__":
    main()
