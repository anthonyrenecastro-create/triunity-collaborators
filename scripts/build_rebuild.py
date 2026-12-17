#!/usr/bin/env python3
"""Generate the research-centric rebuild pages (2026-12-17 directive).

Static HTML consistent with the existing stack. Run from repo root:
    python3 scripts/build_rebuild.py
Legacy pages keep assets/site.css; their nav is patched to the new IA.
"""
from __future__ import annotations
import html, json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = "https://axiomzeta-innovations.com"
UPDATED = "2026-12-17"
NAV = [("Home","/"),("Core Research","/core-research/"),("Technologies","/technologies/"),
       ("Products","/products/"),("Industries","/industries/"),("Publications","/publications/"),
       ("Benchmarks","/benchmarks/"),("Collaborate","/collaborate/"),("About","/about/")]
def esc(v): return html.escape(str(v), quote=True)

def page(path, title, desc, body, current):
    nav = "".join(f'<a href="{u}"{" aria-current=\"page\"" if u==current else ""}>{esc(n)}</a>' for n,u in NAV)
    doc = f"""<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)} | Axiom Zeta Innovations</title>
<meta name="description" content="{esc(desc)}">
<meta name="robots" content="index,follow"><meta name="theme-color" content="#060a18">
<link rel="canonical" href="{BASE}{path}">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Ccircle cx='32' cy='32' r='29' fill='%2307111f' stroke='%23d9b45c'/%3E%3Ctext x='32' y='43' text-anchor='middle' font-family='Georgia' font-size='34' fill='%23d9b45c'%3E%CE%B6%3C/text%3E%3C/svg%3E">
<meta property="og:type" content="website"><meta property="og:site_name" content="Axiom Zeta Innovations">
<meta property="og:title" content="{esc(title)} | Axiom Zeta Innovations">
<meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{BASE}{path}">
<link rel="stylesheet" href="/assets/rebuild.css">
</head><body>
<a class="skip-link" href="#main">Skip to main content</a>
<div class="utility-bar"><div class="wrap utility-inner">
<span>Axiom Zeta Innovations · Research-centric technology company</span>
<span><a href="https://axiomzetainnovations.com/">Corporate website</a> · <a href="/benchmarks/">Validation &amp; benchmarks</a></span>
</div></div>
<header class="site-header"><div class="wrap header-inner">
<a class="brand" href="/" aria-label="Axiom Zeta Innovations home"><span class="brand-mark" aria-hidden="true">ζ</span>
<span class="brand-text"><strong>AXIOM ZETA INNOVATIONS</strong><small>From Theory to Real-World Impact</small></span></a>
<button class="menu-toggle" type="button" aria-expanded="false" aria-controls="main-nav">Menu</button>
<nav class="main-nav" id="main-nav" aria-label="Primary">{nav}</nav>
</div></header>
<main id="main">{body}</main>
<footer class="footer"><div class="wrap">
<div class="footer-grid">
<div><h3>Axiom Zeta Innovations</h3><p>Foundational Research. Sovereign Intelligence. Advanced Engineering.</p></div>
<div><h3>Core Research</h3><ul>{''.join(f'<li><a href="/core-research/{s}/">{esc(n)}</a></li>' for s,n in PILLAR_LINKS)}</ul></div>
<div><h3>Company</h3><ul><li><a href="/technologies/">Technologies</a></li><li><a href="/products/">Products</a></li><li><a href="/industries/">Industries</a></li><li><a href="/about/">About</a></li></ul></div>
<div><h3>Evidence</h3><ul><li><a href="/benchmarks/">Benchmarks</a></li><li><a href="/publications/">Publications</a></li><li><a href="/repositories/">Repositories</a></li><li><a href="/collaborate/">Collaborate</a></li></ul></div>
</div>
<div class="footer-bottom"><span>© 2026 Axiom Zeta Innovations LLC. Research classifications reflect evidence available at publication; theoretical work is labeled as such.</span><span>Updated {UPDATED}</span></div>
</div></footer>
<script>var b=document.querySelector('.menu-toggle'),n=document.getElementById('main-nav');b.addEventListener('click',function(){{var o=n.classList.toggle('open');b.setAttribute('aria-expanded',o)}});</script>
</body></html>"""
    out = ROOT / path.strip("/") / "index.html" if path != "/" else ROOT / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True); out.write_text(doc); return path

PILLARS = [
 dict(slug="ift", name="IFT", full="Interplayed Field Theory", maturity="Theoretical Framework · Mathematical Formulation",
   tag="A unifying framework describing how classical and quantum phenomena emerge from interacting fields.",
   overview="Interplayed Field Theory (IFT) investigates interacting field dynamics as a common substrate for classical and quantum behavior. The program develops mathematical unification frameworks in which forces and phenomena are treated as coupled modes of underlying fields rather than isolated entities, with the long-term objective of a single, testable description of fundamental interactions.",
   objectives=["Formalize interacting-field dynamics across classical and quantum regimes","Develop mathematical unification frameworks with explicit assumptions","Identify falsifiable consequences distinguishable from standard models","Connect field-theoretic structure to computation and information"],
   status="Theoretical and mathematical research. IFT is a framework under development; it has not been experimentally demonstrated as a physical theory, and no claim of unification is made beyond the mathematics published to date.",
   docs=[("Existing IFT research page","/mathematics/interplayed-field-theory/"),("Publications","/publications/"),("Repositories","/repositories/")],
   apps=["Foundational physics research","Field-based computation models","Long-horizon energy and transportation research (theoretical)"]),
 dict(slug="hrm", name="HRM", full="Helical Recursive Manifold", maturity="Mathematical Formulation · Functional Prototype",
   tag="A recursive computational architecture inspired by the brain — learning, reasoning, and adapting through layered, spiral-like processes.",
   overview="The Helical Recursive Manifold (HRM) is a computational model in which state evolves on recursive, topologically structured manifolds. It underpins HRMIT and a broader sovereign-intelligence operating architecture: adaptive intelligence that processes information through layered recursive dynamics instead of purely feed-forward pipelines. The research program is falsifier-driven — components such as memory and attribution have measured support, while topology, field, and geometry contributions have been tested and, where they failed, recorded as falsified rather than retained as claims.",
   objectives=["Recursive computational architectures with measurable learning behavior","Adaptive intelligence and sovereign, local-first AI systems","Topologically driven information processing with validity checks","HRMIT operating-system architecture and agent training research"],
   status="Mathematical formulation with functional prototypes (HRMIT byte-level models, Sentinel falsifier suites). Measured results are reported per configuration; several hypothesized mechanisms were falsified at tested scale and are documented as such.",
   docs=[("Existing HRM research page","/mathematics/hrm/"),("HRMIT","/mathematics/hrmit/"),("Benchmarks","/benchmarks/"),("Repositories","/repositories/")],
   apps=["Sovereign AI architectures","Adaptive monitoring and drift detection","Resource-efficient inference research"]),
 dict(slug="pvram-brmo", name="pVRAM & BRMO", full="Phased Virtual Memory & Bandwidth-Recursive Memory Optimization", maturity="Functional Prototype · Benchmark Validated (internal)",
   tag="A next-generation memory and compression system: bigger performance with fewer resources, built for sovereign and edge AI.",
   overview="pVRAM (Phased Virtual Memory) and BRMO (Bandwidth-Recursive Memory Optimization) are distinct but complementary technologies. pVRAM is an advanced memory architecture governing residency, tiering, and movement of data under tight resource budgets. BRMO is the lossless compression engine family built on those principles — statistical context modeling, long-range match prediction, and structural-dictionary front-ends — measured end-to-end on complete corpora with exact round-trip verification. Together they target sovereign and edge AI infrastructure where memory bandwidth, not raw compute, is the binding constraint.",
   objectives=["Advanced memory residency and bandwidth optimization","Lossless compression with every required byte counted","Resource-efficient computation for edge and sovereign systems","Commercial implementation through the BRMO Nexus product line"],
   status="Functional prototypes with internally benchmark-validated compression results on the full 1,000,000,000-byte enwik9 corpus (see Benchmarks). BRMO Nexus commercial packaging is in development; it is not yet purchasable.",
   docs=[("Benchmarks — both verified configurations","/benchmarks/"),("Memory & Information research","/memory-information/"),("Products","/products/"),("Repositories","/repositories/")],
   apps=["Lossless data compression","Edge AI memory systems","Data sovereignty and archival","Bandwidth-constrained computing"]),
 dict(slug="chaos-reduction-process", name="CRP", full="Chaos Reduction Process", maturity="Theoretical Framework · Mathematical Formulation",
   tag="Bringing order to complex, chaotic systems — measuring instability and guiding systems toward balance.",
   overview="The Chaos Reduction Process (CRP) is a method for adaptive system stabilization: quantifying instability in complex dynamical systems and applying topology-preserving transformations that guide them toward stable regimes. The program includes energy-accounted optimization, so stabilization gains are always reported against their computational and physical cost.",
   objectives=["Adaptive stabilization of chaotic and complex systems","Topology-preserving transformation methods","Computational control systems with stability guarantees","Energy-accounted optimization across AI, robotics, and engineering"],
   status="Theoretical and mathematical research with simulation studies. CRP is not presented as a deployed control technology; applications below are research targets.",
   docs=[("Existing CRP research page","/mathematics/chaos-reduction-process/"),("Publications","/publications/")],
   apps=["AI system stability","Robotics and dynamic stabilization (research)","Engineering control systems (research)"]),
 dict(slug="qagle", name="QAGLE", full="Quantum-Adaptive Geometric Lattice Emergence", maturity="Mathematical Formulation",
   tag="A framework for controlled matter-state transitions and new states of matter — at the mathematical stage.",
   overview="QAGLE (Quantum-Adaptive Geometric Lattice Emergence) develops quantum-adjusted mathematical frameworks for nonlinear field dynamics and matter-state research. The program focuses on formal structure, computational simulation, and numerical validation of the mathematics before any physical interpretation is advanced.",
   objectives=["Quantum-adjusted geometric frameworks","Nonlinear field dynamics and lattice emergence models","Matter-state research with numerical validation","Potential material and energy applications, if the mathematics supports them"],
   status="Mathematical formulation. QAGLE describes a research framework, not a demonstrated transportation, energy, or matter-state technology. Unusual movement or transport claims are explicitly not made.",
   docs=[("Physics & Engineering research","/physics-engineering/"),("Publications","/publications/")],
   apps=["Computational materials modeling (research)","Nonlinear dynamics simulation","Long-horizon energy research (theoretical)"]),
 dict(slug="phase-recursion-ontology", name="Phase Recursion Ontology", full="Phase Recursion Ontology", maturity="Theoretical Framework",
   tag="How reality is organized into repeating, layered phases — and how those layers connect.",
   overview="Phase Recursion Ontology is foundational mathematical and philosophical research into recursive organization across scales: layered phase relationships connecting information, structure, and physical systems. It provides the conceptual map that several Axiom Zeta frameworks draw on, and is published as theory, clearly separated from engineering results.",
   objectives=["Recursive organization across physical and informational scales","Layered phase relationship formalisms","Foundations connecting information, structure, and physical systems"],
   status="Theoretical framework. Published as foundational research; it makes no engineering or experimental claims.",
   docs=[("Existing research page","/mathematics/phase-recursion-ontology/"),("Publications","/publications/")],
   apps=["Foundational research","Framework design for recursive systems","Education and scientific communication"]),
 dict(slug="wfb", name="WFB", full="Waveform Bridging Physics", maturity="Numerical Validation (negative result recorded) · Experimental Engineering research",
   tag="Phase-sensitive waveform interactions, tested numerically — including results that did not support the hypothesis.",
   overview="Waveform Bridging Physics (WFB) studies phase-sensitive waveform interactions and nonlinear tensor frameworks for field-mediated dynamics. The program's matched-energy numerical tests are part of the public record: at tested configurations they showed no standalone advantage, and that negative result is retained rather than hidden. Experimental transportation and propulsion applications remain research questions, not capabilities.",
   objectives=["Phase-sensitive waveform interaction models","Nonlinear tensor frameworks for field-mediated dynamics","Honest numerical validation, including negative controls","Experimental energy and transportation research questions"],
   status="Numerical validation stage with a recorded negative result. WFB is not a demonstrated propulsion, transportation, or energy technology, and no displacement or thrust capability is claimed.",
   docs=[("Physics & Engineering research","/physics-engineering/"),("Benchmarks & validation","/benchmarks/"),("Publications","/publications/")],
   apps=["Field-dynamics simulation","Advanced transportation research (theoretical)","Energy interaction studies (theoretical)"]),
 dict(slug="murmm", name="MURMM", full="Manifold-Unified Resonance Matter Modulation", maturity="Theoretical Framework",
   tag="Resonance-based matter research at the theoretical stage — a driver to be made testable, not a device.",
   overview="MURMM (Manifold-Unified Resonance Matter Modulation) is a theoretical framework for resonance-based, field-mediated material-state modulation. Its role in the Axiom Zeta program is to give transport, energy, and matter-state theories a common, eventually testable formulation. MURMM is distinct from MMURM, a structural candidate inside HRM theory.",
   objectives=["Resonance-based matter-state formulations","Field-mediated material modulation models","Experimental energy and propulsion architectures on paper, pending evidence","Falsifiable formulations before any engineering claim"],
   status="Theoretical only. No matter modulation, propulsion, or material transformation capability is demonstrated or claimed.",
   docs=[("Physics & Engineering research","/physics-engineering/"),("Publications","/publications/")],
   apps=["Theoretical materials research","Long-horizon propulsion concepts (theoretical)"]),
]
PILLAR_LINKS = [(p["slug"], f'{p["name"]} — {p["full"]}') for p in PILLARS]

def cards(items):
    return '<div class="grid">' + "".join(
        f'<article class="card"><div class="accent"></div><span class="badge">{esc(b)}</span><h3>{esc(t)}</h3><p>{esc(d)}</p>{extra}</article>'
        for b,t,d,extra in items) + "</div>"

def build_home():
    pillar_cards = [(p["maturity"].split(" · ")[0], f'{p["name"]} — {p["full"]}', p["tag"],
                     f'<p><a href="/core-research/{p["slug"]}/">Explore {esc(p["name"])} →</a></p>') for p in PILLARS]
    body = f"""
<section class="hero"><div class="wrap">
<p class="eyebrow">Axiom Zeta Innovations · Core Research &amp; Theory Framework</p>
<h1>Foundational Research. Sovereign Intelligence. <span class="gradient">Advanced Engineering.</span></h1>
<p class="lede">Axiom Zeta Innovations develops original scientific and computational frameworks — in field theory, recursive intelligence, memory architecture, and complex systems — and translates them into practical technologies across intelligence, computation, robotics, materials, energy, and transportation.</p>
<p class="lede"><strong>From Theory to Real-World Impact.</strong></p>
<div class="hero-actions"><a class="button primary" href="/core-research/">Explore the eight research pillars</a>
<a class="button" href="/benchmarks/">See verified benchmarks</a>
<a class="button" href="/products/">BRMO Nexus products</a></div>
<figure class="hero-figure"><img src="/assets/axiom-zeta-hero.jpg" alt="Axiom Zeta Innovations — a glass helical hourglass manifold encircled by orbital rings and waveform lines, above a light-path grid leading to a radiant portal and glass domes: from theory to real-world impact." width="1600" height="900">
<figcaption>“The Road We Have Traveled” — from theory to real-world impact.</figcaption></figure>
<div class="metrics">
<div class="metric"><strong>222,466,402</strong><span>bytes — BRMO Combined-Apex archive of the full 1,000,000,000-byte enwik9 corpus (1.779731 bpb), exact SHA-256 round-trip, byte-identical repeat run</span></div>
<div class="metric"><strong>8</strong><span>core research pillars, each with an evidence-based maturity classification</span></div>
<div class="metric"><strong>−9.0%</strong><span>Combined-Apex improvement over the Apex90-only baseline configuration (244,488,257 bytes)</span></div>
<div class="metric"><strong>0</strong><span>theoretical physics results presented as demonstrated technology — classifications separate theory from evidence</span></div>
</div></div></section>
<section class="section"><div class="wrap">
<div class="section-head"><p class="kicker">Core Research</p><h2>Eight pillars, one research ecosystem</h2>
<p>Our identity is not defined by a single product. Each pillar below carries its own page, objectives, development status, and documentation — with maturity labeled by evidence, from theoretical framework to benchmark-validated engineering.</p></div>
{cards(pillar_cards)}
</div></section>
<section class="section"><div class="wrap">
<div class="section-head"><p class="kicker">Validated achievement</p><h2>Compression you can verify</h2>
<p>BRMO Combined-Apex compressed the complete enwik9 corpus from 1,000,000,000 bytes to <strong>222,466,402 bytes</strong> — 22.2466% of input — with exact SHA-256 round-trip restoration and a byte-identical second run. The Apex90-only baseline configuration measured 244,488,257 bytes. Both configurations are labeled and documented on the Benchmarks page; predictive language-model scores are reported separately from archive performance.</p></div>
<p><a class="button primary" href="/benchmarks/">Open the Benchmarks &amp; Validation Center</a></p>
</div></section>
<section class="section"><div class="wrap">
<div class="section-head"><p class="kicker">Pathways</p><h2>Products, publications, collaboration</h2></div>
{cards([("In development","BRMO Nexus","The primary near-term commercial offering: BRMO compression as a product — Nexus $99, Portable $179.99, Apex enterprise (pricing TBD). Checkout is not yet live; join the interest list via Collaborate.",'<p><a href="/products/">Products →</a></p>'),
("Open record","Publications & Benchmarks","Papers, formulations, benchmark records, and reproducibility documentation — including negative results.",'<p><a href="/publications/">Publications →</a></p>'),
("Partners","Collaborate","Research institutions, universities, engineers, enterprise partners, licensing, and strategic opportunities.",'<p><a href="/collaborate/">Collaborate →</a></p>')])}
</div></section>"""
    return page("/", "Axiom Zeta Innovations — Foundational Research, Sovereign Intelligence, Advanced Engineering",
                "Axiom Zeta Innovations: eight core research pillars from IFT and HRM to pVRAM/BRMO, verified compression benchmarks, and sovereign AI technologies. From Theory to Real-World Impact.", body, "/")

def build_core_research():
    items = [(p["maturity"], f'{p["name"]} — {p["full"]}', p["tag"], f'<p><a href="/core-research/{p["slug"]}/">Technical overview →</a></p>') for p in PILLARS]
    body = f"""<section class="hero"><div class="wrap"><p class="eyebrow">Core Research</p>
<h1>Eight interconnected <span class="gradient">research divisions</span></h1>
<p class="lede">Each division has a dedicated page with technical overview, research objectives, development status, supporting documentation, and potential applications. Maturity classifications — Theoretical Framework, Mathematical Formulation, Numerical Validation, Functional Prototype, Benchmark Validated, Commercial Product, Experimental Engineering — reflect evidence, not aspiration.</p></div></section>
<section class="section"><div class="wrap">{cards(items)}
<div class="note">Theoretical physics, proposed propulsion, and matter-modulation concepts on this site are research frameworks. They are not presented as experimentally demonstrated technologies unless supporting evidence is cited on the pillar page.</div>
</div></section>"""
    return page("/core-research/", "Core Research — Eight Pillars",
                "The eight Axiom Zeta Innovations research pillars: IFT, HRM, pVRAM & BRMO, CRP, QAGLE, Phase Recursion Ontology, WFB, and MURMM, each with evidence-based maturity classification.", body, "/core-research/")

def build_pillars():
    paths = []
    for p in PILLARS:
        objs = "".join(f"<li>{esc(o)}</li>" for o in p["objectives"])
        docs = "".join(f'<li><a href="{u}">{esc(n)}</a></li>' for n,u in p["docs"])
        apps = "".join(f"<li>{esc(a)}</li>" for a in p["apps"])
        others = "".join(f'<li><a href="/core-research/{q["slug"]}/">{esc(q["name"])} — {esc(q["full"])}</a></li>' for q in PILLARS if q is not p)
        body = f"""<section class="hero"><div class="wrap"><p class="eyebrow">Core Research · {esc(p["name"])}</p>
<h1>{esc(p["name"])} <span class="gradient">{esc(p["full"])}</span></h1>
<p class="lede">{esc(p["tag"])}</p>
<p><span class="badge">{esc(p["maturity"])}</span></p></div></section>
<section class="section"><div class="wrap">
<h2>Technical overview</h2><p>{esc(p["overview"])}</p>
<h2>Research objectives</h2><ul>{objs}</ul>
<h2>Development status</h2><p>{esc(p["status"])}</p>
<div class="grid two">
<article class="card"><h3>Supporting documentation</h3><ul>{docs}</ul></article>
<article class="card"><h3>Potential applications</h3><ul>{apps}</ul></article>
</div>
<h2>Connected pillars</h2><ul>{others}</ul>
<p><a href="/core-research/">← All core research</a></p>
</div></section>"""
        paths.append(page(f'/core-research/{p["slug"]}/', f'{p["name"]} — {p["full"]}', p["tag"], body, "/core-research/"))
    return paths

TECH = [
 ("In development","BRMO Nexus","Commercial packaging of the BRMO compression engine for desktop and workstation use. Pricing announced; checkout not yet live.","/products/"),
 ("Coming soon","BRMO Nexus Portable","Portable edition of BRMO Nexus for field and removable-media workflows.","/products/"),
 ("Coming soon","BRMO Nexus Apex","Enterprise edition with deployment and support options; pricing to be determined.","/products/"),
 ("Benchmark validated (internal)","BRMO Flash Neural","Neural-assisted BRMO configuration; full-enwik9 Apex90-only baseline archive measured at 244,488,257 bytes with exact round-trip.","/benchmarks/"),
 ("Benchmark validated (internal)","BRMO-EVIE-Atlantean Hybrid","Combined-Apex configuration: structural-dictionary front-end into Apex90 mixed3+match — 222,466,402-byte full-enwik9 archive, deterministic, no trained weights in the measured mode.","/benchmarks/"),
 ("Functional prototype","EVIE","Evolutionary Versatile Intelligence Engine — sovereign, locally operated language-model research platform.","/core-research/hrm/"),
 ("Functional prototype","EVIE-CE","Byte-level compression-oriented predictor. Held-out predictive score 1.3001 bits/byte is cross-entropy, not archive size; see Benchmarks for the distinction.","/benchmarks/"),
 ("In development","EVIE Sovereign Inference","Local-first inference stack for EVIE models under user control, without cloud dependency.","/industries/"),
 ("In development","EVIE 2.5B","Larger-scale EVIE configuration under development; not a released model.","/technologies/"),
 ("Functional prototype","pVRAM","Phased Virtual Memory architecture for residency and bandwidth management in resource-constrained systems.","/core-research/pvram-brmo/"),
 ("Available","QuadraSeer","Sovereign AI assistant product line from Axiom Zeta Innovations, sold through the corporate site.","https://axiomzetainnovations.com/"),
 ("Functional prototype","Triunity","Multi-agent collaboration architecture research.","/research/triunity/"),
 ("Theoretical framework","Harmonium","Whitepaper-stage framework research; no product claim.","/publications/"),
 ("Experimental engineering research","Aeon Dawn Ascendant","Advanced propulsion concept research. Theoretical and simulation stage only; no demonstrated propulsion capability.","/core-research/wfb/"),
]
def build_technologies():
    items=[(s,n,d,f'<p><a href="{u}">Learn more →</a></p>') for s,n,d,u in TECH]
    body=f"""<section class="hero"><div class="wrap"><p class="eyebrow">Technologies</p>
<h1>Research, expressed as <span class="gradient">technology</span></h1>
<p class="lede">How the core research informs specific technologies and engineering initiatives. Statuses are labeled honestly — available, in development, coming soon, prototype, or theoretical — and no dependency or maturity is implied beyond the evidence.</p></div></section>
<section class="section"><div class="wrap">{cards(items)}</div></section>"""
    return page("/technologies/","Technologies","Axiom Zeta technology ecosystem: BRMO Nexus line, EVIE family, pVRAM, QuadraSeer, Triunity, Harmonium, and Aeon Dawn Ascendant, with honest development status.",body,"/technologies/")

def build_products():
    body="""<section class="hero"><div class="wrap"><p class="eyebrow">Products</p>
<h1>BRMO Nexus — <span class="gradient">compression as a product</span></h1>
<p class="lede">BRMO Nexus is the primary near-term commercial offering of Axiom Zeta Innovations, built on the benchmark-validated BRMO engine. Pricing is announced below; checkout, download, and licensing infrastructure are still being finalized, so no purchase is taken on this page yet.</p></div></section>
<section class="section"><div class="wrap"><div class="grid">
<article class="card"><div class="accent"></div><span class="badge">In development</span><h3>BRMO Nexus</h3>
<p class="price">$99</p><p>Digital download edition for desktop and workstation compression workflows.</p>
<p><a class="button" href="/collaborate/">Register interest</a></p></article>
<article class="card"><div class="accent"></div><span class="badge">Coming soon</span><h3>BRMO Nexus Portable</h3>
<p class="price">$179.99</p><p>Portable edition for field, removable-media, and air-gapped workflows.</p>
<p><a class="button" href="/collaborate/">Register interest</a></p></article>
<article class="card"><div class="accent"></div><span class="badge">Coming soon</span><h3>BRMO Nexus Apex</h3>
<p class="price">Enterprise</p><p>Enterprise edition with deployment and support options. Pricing to be determined.</p>
<p><a class="button" href="/collaborate/">Contact us</a></p></article>
</div>
<div class="note">Status honesty: BRMO Nexus is not yet purchasable. When checkout opens, this page will link the live purchase workflow; until then, the contact pathway above is the way to register interest or discuss enterprise evaluation. Benchmark evidence for the underlying engine is on the <a href="/benchmarks/">Benchmarks</a> page.</div>
<h2>Also available</h2>
<p>QuadraSeer, our sovereign AI assistant line, is available through the <a href="https://axiomzetainnovations.com/">corporate website</a>. AI Change Radar and other software services are supporting offerings; they do not define the company's research identity.</p>
</div></section>"""
    return page("/products/","Products — BRMO Nexus","BRMO Nexus $99, Nexus Portable $179.99, Nexus Apex enterprise (TBD). In development; checkout not yet live — register interest.",body,"/products/")

INDUSTRIES=[
 ("Sovereign AI","Local-first intelligence, resource-efficient inference, data sovereignty, and independent computational infrastructure — HRM, EVIE, and pVRAM/BRMO research applied to AI you control."),
 ("Robotics","Adaptive intelligence, advanced sensing materials, autonomous systems, and dynamic stabilization research (CRP, HRM). Research-stage; no deployed robotics product is claimed."),
 ("Advanced Transportation","Experimental propulsion architectures and field-dynamics research (WFB, QAGLE, MURMM, Aeon Dawn). Theoretical and numerical stage only — no demonstrated propulsion or transport capability."),
 ("Clean Energy","Energy optimization, field-interaction research, resonance-based energy investigations, and computational efficiency. Investigational; no energy-generation claim is made."),
 ("Material Innovation","Advanced sensing materials, matter-state research, responsive materials, and computational material modeling (QAGLE, MURMM). Mathematical and simulation stage."),
 ("Human Potential","Democratized access to technology, educational opportunity, economic development, human-machine collaboration, and accessible computational resources."),
]
def build_industries():
    items=[("Sector",n,d,"") for n,d in INDUSTRIES]
    body=f"""<section class="hero"><div class="wrap"><p class="eyebrow">Industries</p>
<h1>Where the research <span class="gradient">aims to matter</span></h1>
<p class="lede">Six principal sectors organize the potential real-world impact of Axiom Zeta research. Each sector note states the current evidence stage; potential is labeled as potential.</p></div></section>
<section class="section"><div class="wrap">{cards(items)}</div></section>"""
    return page("/industries/","Industries","Six application sectors: Sovereign AI, Robotics, Advanced Transportation, Clean Energy, Material Innovation, and Human Potential — with evidence stage stated per sector.",body,"/industries/")

def build_benchmarks():
    body="""<section class="hero"><div class="wrap"><p class="eyebrow">Benchmarks · Research &amp; Validation Center</p>
<h1>Measured results, <span class="gradient">labeled by configuration</span></h1>
<p class="lede">Every figure below names its exact configuration. Archive performance (bytes produced by a complete compressor) is reported separately from predictive language-model scores (cross-entropy bits per byte), which are not archive sizes.</p></div></section>
<section class="section"><div class="wrap">
<h2>Full enwik9 lossless compression — two verified configurations</h2>
<div class="table-scroll"><table>
<tr><th>Measure</th><th>BRMO Combined-Apex</th><th>Apex90-only baseline</th></tr>
<tr><td>Corpus</td><td colspan="2">enwik9, <strong>1,000,000,000 bytes</strong>, SHA-256 <code>159b8535…</code> verified before the run</td></tr>
<tr><td>Mode</td><td>Structural-dictionary front-end into Apex90 mixed3+match; no trained weights; dictionary counted in-archive</td><td>Apex90 mixed3+match statistical engine alone</td></tr>
<tr><td>Archive size</td><td><strong>222,466,402 bytes</strong></td><td><strong>244,488,257 bytes</strong></td></tr>
<tr><td>Density</td><td><strong>1.779731 bits/byte</strong> (22.2466% of input; ≈77.75% reduction)</td><td><strong>1.9559 bits/byte</strong></td></tr>
<tr><td>Round-trip</td><td colspan="2">Exact SHA-256 restoration of the original corpus</td></tr>
<tr><td>Determinism</td><td>Second full run produced a <strong>byte-identical archive</strong>; archive SHA-256 <code>44bf6ed67349b8ee79d875975b08d2c8ca1e1eef6878857098cb2a2f166743dd</code></td><td>Baseline reproduced</td></tr>
<tr><td>Runtime</td><td>Compress 4,573.6 s · Decompress 1,624.1 s</td><td>—</td></tr>
<tr><td>Record</td><td><code>full-enwik9-combined-apex-results.json</code>, private BRMO-EVIE-Atlantean-Hybrid repository, commit <code>a60ea4f</code>, evidence under <code>evidence/full-enwik9-combined-apex/</code></td><td>Site benchmark record, 2026-12-13</td></tr>
</table></div>
<p>Combined-Apex beats the Apex90-only baseline by <strong>22,021,855 bytes (−9.0%)</strong>. The two numbers are different configurations of the same engine family; neither replaces the other, and both are reported with their mode so the comparison is auditable.</p>
<h2>Predictive model scores are not archive sizes</h2>
<p>EVIE-CE, our byte-level neural predictor, measured <strong>1.3001 bits/byte held-out cross-entropy</strong>. That is a prediction score on held-out data before model weights, coder overhead, and archive structure are counted — it is not a compressed archive and must not be compared directly with the archive figures above. Neural-predictor research continues under the <a href="/core-research/pvram-brmo/">pVRAM &amp; BRMO</a> and <a href="/core-research/hrm/">HRM</a> pillars.</p>
<h2>Validation practice</h2>
<ul>
<li>Exact reconstruction verified by SHA-256 on every reported archive.</li>
<li>Determinism proven by byte-identical repeat runs where claimed.</li>
<li>Every required byte counted: dictionary and metadata live inside the archive figure.</li>
<li>Negative results retained — e.g., WFB matched-energy tests showing no standalone advantage are part of the record.</li>
<li>Maturity classifications on pillar pages separate theory, formulation, numerical validation, prototypes, and benchmark-validated engineering.</li>
</ul>
<p>Supporting material: <a href="/publications/">Publications</a> · <a href="/laboratory/">Experimental Laboratory</a> · <a href="/validation-collaboration/">Validation &amp; Collaboration record</a> · <a href="/repositories/">Repositories</a></p>
</div></section>"""
    return page("/benchmarks/","Benchmarks & Validation Center","BRMO Combined-Apex full enwik9: 222,466,402 bytes, 1.779731 bpb, exact SHA-256 round-trip, deterministic. Apex90-only baseline: 244,488,257 bytes. Archive vs predictive scores distinguished.",body,"/benchmarks/")

def build_collaborate():
    aud=[("Research institutions & universities","Joint research, independent validation, and replication studies of published frameworks and benchmarks."),
    ("Independent scientists & engineers","Collaboration on open research tracks, falsifier suites, and reproducibility work."),
    ("Open-source developers","Contributions to public repositories under their stated licenses."),
    ("Enterprise technology partners","Evaluation of BRMO Nexus Apex and sovereign-AI infrastructure for deployment."),
    ("Private investors","Research-portfolio and commercialization discussions."),
    ("Technology licensing partners","Licensing of Axiom Zeta frameworks and implementations."),
    ("Strategic acquisitions & acquihire","Qualified strategic inquiries regarding the research portfolio and team.")]
    items=[("Pathway",n,d,"") for n,d in aud]
    body=f"""<section class="hero"><div class="wrap"><p class="eyebrow">Collaborate</p>
<h1>Work with <span class="gradient">Axiom Zeta</span></h1>
<p class="lede">Dedicated pathways for qualified organizations and researchers to explore the Axiom Zeta portfolio. Proprietary intellectual property is protected: private repositories, confidential implementation details, and unpublished patent-sensitive material are shared only under agreement.</p>
<p><a class="button primary" href="mailto:anthony.castro@axiomzetainnovations.com">anthony.castro@axiomzetainnovations.com</a></p></div></section>
<section class="section"><div class="wrap">{cards(items)}
<div class="note">Registering interest in BRMO Nexus, Nexus Portable, or Nexus Apex: email us with the edition and your use case, and we will notify you when checkout opens.</div>
</div></section>"""
    return page("/collaborate/","Collaborate","Collaboration pathways: research institutions, universities, scientists, engineers, enterprise partners, investors, licensing, and strategic opportunities.",body,"/collaborate/")

def build_about():
    body="""<section class="hero"><div class="wrap"><p class="eyebrow">About</p>
<h1>A multidisciplinary technology company, <span class="gradient">built on original research</span></h1>
<p class="lede">Axiom Zeta Innovations LLC is a Texas technology company translating original scientific and computational research into practical technologies. It is not simply an AI company, software vendor, or theoretical research organization.</p></div></section>
<section class="section"><div class="wrap">
<h2>Positioning</h2>
<p>Axiom Zeta Innovations develops original scientific and computational frameworks with the objective of translating them into practical technologies across intelligence, computation, robotics, materials, energy, and transportation. Our identity is not defined by a single product; our products are practical expressions of a broader research ecosystem.</p>
<p><strong>Foundational Research. Sovereign Intelligence. Advanced Engineering. From Theory to Real-World Impact.</strong></p>
<h2>How we work</h2>
<ul>
<li><strong>Evidence-labeled research:</strong> every pillar carries a maturity classification; theory is never dressed as demonstration.</li>
<li><strong>Falsifier-driven:</strong> negative results are recorded and published alongside positive ones.</li>
<li><strong>Sovereign by design:</strong> local-first intelligence and infrastructure under the user's control.</li>
<li><strong>Counted bytes:</strong> compression claims include every required byte and verify by exact hash.</li>
</ul>
<h2>Explore</h2>
<p><a href="/core-research/">Core Research</a> · <a href="/technologies/">Technologies</a> · <a href="/products/">Products</a> · <a href="/benchmarks/">Benchmarks</a> · <a href="/collaborate/">Collaborate</a> · <a href="https://axiomzetainnovations.com/">Corporate website</a></p>
</div></section>"""
    return page("/about/","About Axiom Zeta Innovations","Axiom Zeta Innovations LLC: foundational research, sovereign intelligence, advanced engineering — from theory to real-world impact.",body,"/about/")

REDIRECTS=[
 ("/mathematics/interplayed-field-theory/","/core-research/ift/"),
 ("/mathematics/hrm/","/core-research/hrm/"),
 ("/mathematics/chaos-reduction-process/","/core-research/chaos-reduction-process/"),
 ("/mathematics/phase-recursion-ontology/","/core-research/phase-recursion-ontology/"),
]
def patch_legacy_nav():
    nav="".join(f'<a href="{u}">{esc(n)}</a>' for n,u in NAV)
    changed=[]
    for f in ROOT.rglob("index.html"):
        rel="/"+str(f.parent.relative_to(ROOT))+"/" if f.parent!=ROOT else "/"
        if rel in ("/",) or rel.startswith(("/core-research/","/technologies/","/products/","/industries/","/benchmarks/","/collaborate/","/about/")):
            continue
        s=f.read_text()
        s2=re.sub(r'(<nav class="main-nav"[^>]*>).*?(</nav>)', lambda m: m.group(1)+nav+m.group(2), s, flags=re.S)
        if s2!=s: f.write_text(s2); changed.append(rel)
    return changed

def write_vercel_and_sitemap(paths):
    v=json.loads((ROOT/"vercel.json").read_text())
    v["redirects"]=[{"source":a.rstrip("/"),"destination":b,"permanent":True} for a,b in REDIRECTS]+[
                     {"source":a,"destination":b,"permanent":True} for a,b in REDIRECTS]
    (ROOT/"vercel.json").write_text(json.dumps(v,indent=2))
    routes=sorted(set(paths+["/publications/","/repositories/","/laboratory/","/research/","/research/triunity/",
        "/mathematics/","/mathematics/hrmit/","/mathematics/hieromathematics/","/mathematics/hieroboolean/",
        "/artificial-intelligence/","/memory-information/","/physics-engineering/","/validation-collaboration/"]))
    urls="".join(f"<url><loc>{BASE}{r}</loc><lastmod>{UPDATED}</lastmod></url>" for r in routes)
    (ROOT/"sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
    return routes

if __name__=="__main__":
    paths=[build_home(),build_core_research()]+build_pillars()+[
        build_technologies(),build_products(),build_industries(),
        build_benchmarks(),build_collaborate(),build_about()]
    print("generated:",*paths,sep="\n  ")
    print("legacy nav patched:",patch_legacy_nav())
    print("sitemap routes:",len(write_vercel_and_sitemap(paths)))
