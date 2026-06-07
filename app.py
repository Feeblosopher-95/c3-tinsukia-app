"""
C3 Tinsukia Action Plan — AI Implementation Assistant
Helps ground the C3 × ASRLM Tinsukia District Action Plan 2026
"""

import streamlit as st
import json
import os
import re
from datetime import datetime

# ─── PAGE CONFIG ───────────────────────────────────────────────────────────

st.set_page_config(
    page_title="C3 Tinsukia — AI Implementation Assistant",
    page_icon="🤝",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─── EMBEDDED PLAN KNOWLEDGE ───────────────────────────────────────────────

PLAN_DATA = {
    "district": "Tinsukia, Assam",
    "coordinator": "Romario Gogoi",
    "stage": "Infant / Pre-Setup",
    "horizon": "12 Months",
    "partners": "C3 State Team + Tinsukia DMMU ASRLM",
    "situation": {
        "school_dropouts": "61.7%",
        "child_marriage_rate": "19.8%",
        "secondary_enrolment": "87.2%",
        "female_literacy": "41%",
        "women_with_anaemia": "62.3%",
        "institutional_deliveries": "14,523",
        "domestic_violence_pct": "66.4%",
        "cd_blocks": 7,
        "clfs_count": 757,
    },
    "context": {
        "tea_estate_geography": "Access barriers for outreach",
        "school_mergers": "Girl dropout trigger — 14,523 dropouts",
        "high_anaemia": "Health convergence priority — 62.3% women",
        "low_crime_reporting": "Trust building needed",
        "diverse_communities": "Multilingual IEC essential — Motok, Moran, Tea Tribe",
    },
    "phases": [
        {
            "phase": 1,
            "title": "Foundation & Relationship Building",
            "timeline": "Month 1 – 2",
            "tasks": [
                {
                    "task": "District Entry & Stakeholder Mapping",
                    "lead": "C3 DC + DMMU",
                    "details": "Meet DMMU head, all 7 BPMs, District Collector office, SP, WCD CDPO, DLSA, OSC, and NHM district officer. Map all CLFs — identify 2–3 pilot blocks. Identify existing GPPs, VO-SACs, CLF-SACs.",
                    "output": "Stakeholder map + Block Readiness Assessment",
                },
                {
                    "task": "C3 State Team Orientation Visit",
                    "lead": "JOINT + DMMU",
                    "details": "Orient DPM and BPMs on GRC SOP, NXK guidelines. Walk through GRC Advisory. Agree on 2 pilot blocks. Share ASRLM CLF training data.",
                    "output": "Joint workplan with DMMU + 2 pilot blocks identified",
                },
                {
                    "task": "Gender & Development Profile Dissemination",
                    "lead": "C3 DC",
                    "details": "Present Tinsukia Gender Profile to DMMU, BPMs, line departments. Tailor to audience. Use data (child marriage, dropouts, anaemia) to argue urgency.",
                    "output": "Evidence-based buy-in from DMMU & line departments",
                },
            ],
        },
        {
            "phase": 2,
            "title": "Institutional Mechanism Strengthening & NXK Setup",
            "timeline": "Month 2 – 5",
            "tasks": [
                {
                    "task": "GPP & VO-SAC Activation in Pilot Blocks",
                    "lead": "C3 DC + ASRLM BPM",
                    "details": "Ensure GPPs trained and VO-SACs functional. Co-facilitate GPP training using ASRLM's 17 Gender Modules (Modules 1–8 in Year 1). Include tea-belt VO-SACs.",
                    "output": "At least 20 trained GPPs + 2 functional VO-SACs per pilot block",
                },
                {
                    "task": "Naari Xurokhya Kokh (NXK) Constitution",
                    "lead": "JOINT + DMMU",
                    "details": "Constitute NXK in pilot CLFs with PRI members, ASHA, AWW, GPP, Police, Lawyer, Jeevika Sakhis. Ensure tea estate community representation — Motok, Moran, Tea Tribe.",
                    "output": "2 NXKs constituted in pilot CLFs",
                },
                {
                    "task": "GRC Facilitator Selection & Orientation",
                    "lead": "C3 DC + DMMU",
                    "details": "Select 1–2 GRC Facilitators per pilot block (preferably women from local SHG networks). Orient on case management, EQUAL portal, referral pathways, confidentiality.",
                    "output": "2–4 trained GRC Facilitators",
                },
            ],
        },
        {
            "phase": 3,
            "title": "GRC Operationalisation",
            "timeline": "Month 5 – 7",
            "tasks": [
                {
                    "task": "GRC Setup in Pilot Blocks",
                    "lead": "C3 DC + Nodal CLF",
                    "details": "Identify GRC space in Nodal CLF. Set up with furniture, computer, IEC materials. Install EQUAL MIS. Display referral directory, GRC charter, helpline numbers.",
                    "output": "2 GRCs set up and functional in pilot blocks",
                },
                {
                    "task": "GRC Facilitator Case Management Training",
                    "lead": "C3 State Team + DC",
                    "details": "Intensive training on case intake, documentation, counselling principles, referral tracking, and EQUAL MIS data entry. Include role-play and shadowing.",
                    "output": "GRC Facilitators certified in case management",
                },
                {
                    "task": "Community Outreach & IEC Campaign",
                    "lead": "C3 DC + GRC Facilitator",
                    "details": "Conduct Gram Sabha/ward-level meetings. Distribute IEC in Assamese, Sadri, and local dialects. Announce GRC open days and services. Focus on tea estates.",
                    "output": "IEC deployed in 2 blocks + community awareness sessions held",
                },
            ],
        },
        {
            "phase": 4,
            "title": "Case Management & Service Delivery",
            "timeline": "Month 6 – 10",
            "tasks": [
                {
                    "task": "GRC Case Intake & Management",
                    "lead": "GRC FACILITATOR + C3 DC mentors",
                    "details": "Receive, document, and manage cases. Establish referral directory with OSC, DLSA, Police, Health. Ensure confidentiality protocols. Hold minimum 2 GRC Open Days per week.",
                    "output": "GRC receiving cases with documentation",
                },
                {
                    "task": "EQUAL MIS Entry & Data Quality",
                    "lead": "C3 DC mentors + GRC Facilitator",
                    "details": "Enter all cases in EQUAL within 24 hours. Co-review first referrals. Document case studies. Flag EQUAL access issues to BMMU/DMMU.",
                    "output": "First 10 cases documented in EQUAL + referral directory activated",
                },
            ],
        },
        {
            "phase": 5,
            "title": "Convergence, Monitoring & Sustainability",
            "timeline": "Month 9 – 12",
            "tasks": [
                {
                    "task": "District Level Coordination Committee (DLCC) Engagement",
                    "lead": "DMMU leads + C3 DC supports",
                    "details": "Prepare quarterly DLCC agenda with GRC performance data. Present case data from EQUAL MIS. Push for MoUs with OSC, DLSA, police. Advocate for GRC in District Annual Plan.",
                    "output": "GRC agenda in quarterly DLCC + at least 1 referral MoU",
                },
                {
                    "task": "Tinsukia-Specific Convergence Actions",
                    "lead": "JOINT",
                    "details": "Link GRC to AWW+ASHA for anaemia referrals. Use GRC for dropout alerts from SMCs. Formalize Zero FIR/DIR referral with Police. Warm handoff to Sadiya OSC. Legal literacy camps with DLSA.",
                    "output": "Referral Directory completed + 3+ active department linkages",
                },
                {
                    "task": "Gender Fund Initiation & Sustainability Planning",
                    "lead": "NODAL CLF + C3 DC facilitates",
                    "details": "Facilitate Gender Fund before ASRLM's 3-year O&M ends. Present at CLF AGM. Explore DMF (coal mining) and tea estate CSR funding.",
                    "output": "Gender Fund bank account opened + 1 SHG contribution round completed",
                },
                {
                    "task": "Review, Reporting & Year 2 Planning",
                    "lead": "C3 DC + JOINT REVIEW",
                    "details": "12-month review with C3 State + DMMU. Review GRC parameters checklist. Monthly reports. Identify blocks 3 and 4 for Year 2. Document 2–3 case studies per GRC.",
                    "output": "Year 1 review report + Year 2 block expansion plan",
                },
            ],
        },
    ],
    "departments": [
        {
            "name": "NHM / Health",
            "priority": "62.3% anaemia in women; tea belt nutrition crisis",
            "dc_action": "Co-design ASHA–GRC referral protocol for anaemia + IPV cases",
            "dmmu_action": "Facilitate NHM district nodal officer at DLCC",
        },
        {
            "name": "DEO / Education",
            "priority": "14,523 dropouts; girls hit hardest by school mergers",
            "dc_action": "Link GRC with BEOs to receive dropout alerts; run awareness in schools",
            "dmmu_action": "Include education dept in DLCC agenda; share dropout data with GRC",
        },
        {
            "name": "WCD / CDPO",
            "priority": "No OSC in Tinsukia town; Sadiya OSC is distant",
            "dc_action": "Map AWW centers as first-contact points; warm referral to OSC",
            "dmmu_action": "Formalize GRC–OSC referral MoU at district level",
        },
        {
            "name": "Police / SP",
            "priority": "66.4% of crimes = domestic violence; low FIR rates expected",
            "dc_action": "Meet Mahila Thana / Women Help Desk; sensitize on GRC role",
            "dmmu_action": "Facilitate SP/DSP at GRC inauguration; ensure police on DLCC",
        },
        {
            "name": "DLSA",
            "priority": "Low legal awareness, especially in tea belts",
            "dc_action": "Coordinate quarterly legal literacy camps at GRC with DLSA",
            "dmmu_action": "Issue formal request to DLSA for para-legal support at GRC",
        },
        {
            "name": "Panchayati Raj (PRI)",
            "priority": "Mahila Sabha potential; GPDP gender integration",
            "dc_action": "Orient elected women PRI members as NXK members",
            "dmmu_action": "Include PRI in block-level Gender Forum meetings",
        },
    ],
    "monitoring_indicators": {
        "grcs_set_up": "2 Pilot Blocks",
        "nxks_constituted": "2 CLFs",
        "gpps_trained": "40+ (20/block)",
        "cases_in_equal_mis": "≥25 entries",
        "grc_open_days_week": "Min. 2 → 5",
        "line_dept_linkages": "≥3 active",
        "grc_facilitators_trained": "2–4 (1–2/block)",
        "gender_fund": "Account Open",
    },
    "year1_budget": "₹1.5L setup + O&M per GRC",
}

# ─── HELPER FUNCTIONS ──────────────────────────────────────────────────────

def get_phase_data(phase_num):
    """Get a specific phase by number."""
    for p in PLAN_DATA["phases"]:
        if p["phase"] == phase_num:
            return p
    return None

def search_plan(query):
    """Simple keyword search across the plan data."""
    query = query.lower()
    results = []

    # Search phases
    for p in PLAN_DATA["phases"]:
        for t in p["tasks"]:
            search_text = f"{t['task']} {t['details']} {t['output']}".lower()
            if query in search_text:
                results.append({
                    "type": "Task",
                    "phase": f"Phase {p['phase']}: {p['title']}",
                    "task": t["task"],
                    "details": t["details"],
                    "output": t["output"],
                    "lead": t["lead"],
                })

    # Search departments
    for d in PLAN_DATA["departments"]:
        search_text = f"{d['name']} {d['priority']} {d['dc_action']} {d['dmmu_action']}".lower()
        if query in search_text:
            results.append({
                "type": "Department",
                "name": d["name"],
                "priority": d["priority"],
                "dc_action": d["dc_action"],
                "dmmu_action": d["dmmu_action"],
            })

    # Search context
    for key, val in PLAN_DATA["context"].items():
        if query in key.lower() or query in val.lower():
            results.append({
                "type": "Context",
                "key": key.replace("_", " ").title(),
                "value": val,
            })

    return results

def get_phase_progress(phase_num):
    """Get default progress state for a phase."""
    key = f"phase_{phase_num}_progress"
    if key not in st.session_state:
        st.session_state[key] = 0
    return st.session_state[key]

# ─── AI ASSISTANT LOGIC ────────────────────────────────────────────────────

def generate_ai_response(user_query, mode="offline"):
    """Generate response based on the plan knowledge."""
    query = user_query.lower()

    # Check for OpenAI API key
    api_key = os.environ.get("OPENAI_API_KEY", "")
    if api_key and mode == "online":
        try:
            import openai
            client = openai.OpenAI(api_key=api_key)

            system_prompt = """You are the C3 Tinsukia Action Plan AI Assistant. 
You have deep knowledge of the C3 × ASRLM Tinsukia District Action Plan 2026.

Key facts:
- District: Tinsukia, Assam. Coordinator: Romario Gogoi
- Stage: Infant/Pre-Setup — no GRC or NXK exists yet
- 12-month horizon across 5 phases
- Partners: C3 State Team + Tinsukia DMMU (ASRLM)
- 7 CD Blocks, 757 CLFs statewide
- Domestic violence = 66.4% of gender crimes
- Anaemia: 62.3% of women. Child marriage: 19.8%. School dropouts: 14,523
- Key context: tea estate geography, school mergers, diverse communities

PHASES:
1. Foundation & Relationship Building (Month 1-2): Stakeholder mapping, state team orientation, gender profile dissemination
2. Institutional Mechanism Strengthening & NXK Setup (Month 2-5): GPP/VO-SAC activation, NXK constitution, GRC Facilitator selection
3. GRC Operationalisation (Month 5-7): GRC setup, case management training, community IEC campaign
4. Case Management & Service Delivery (Month 6-10): Case intake, EQUAL MIS entry, referrals
5. Convergence, Monitoring & Sustainability (Month 9-12): DLCC engagement, convergence actions, Gender Fund, Year 2 planning

Departments: NHM/Health, DEO/Education, WCD/CDPO, Police/SP, DLSA, Panchayati Raj
Year 1 Monitoring: 2 GRCs, 2 NXKs, 40+ GPPs, ≥25 cases in EQUAL, ≥3 line dept linkages

Answer questions about implementation, suggest next steps, help troubleshoot challenges.
Be practical and rooted in the plan's specifics. Use data from the plan where relevant."""

            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_query},
                ],
                temperature=0.7,
                max_tokens=800,
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"⚠️ AI service error: {str(e)}. Falling back to offline mode."

    # ─── OFFLINE / RULE-BASED MODE ───────────────────────────────────────

    # Greetings
    if any(g in query for g in ["hello", "hi ", "hey", "namaste", "greetings"]):
        return (
            "👋 **Namaste!** I'm your AI Implementation Assistant for the C3 × ASRLM "
            "Tinsukia District Action Plan 2026.\n\n"
            "I can help you with:\n"
            "- 🔍 Answering questions about the action plan\n"
            "- 📋 Tracking phase-wise progress\n"
            "- 🤝 Stakeholder & referral guidance\n"
            "- 📊 Monitoring indicators & targets\n"
            "- 📝 Case documentation support\n\n"
            "**What would you like to explore today?**"
        )

    # Phase-specific queries
    if "phase 1" in query or "foundation" in query:
        p = get_phase_data(1)
        if p:
            text = f"## 📍 Phase 1: {p['title']} ({p['timeline']})\n\n"
            for t in p["tasks"]:
                text += f"### ✅ {t['task']}\n**Lead:** {t['lead']}\n\n{t['details']}\n\n**📌 Output:** {t['output']}\n\n"
            text += "\n**💡 Key Tip:** Start by scheduling meetings with DMMU head and all 7 BPMs. The stakeholder map is your foundation for everything else."
            return text

    if "phase 2" in query or "institutional" in query or "nxk" in query.lower():
        p = get_phase_data(2)
        if p:
            text = f"## 📍 Phase 2: {p['title']} ({p['timeline']})\n\n"
            for t in p["tasks"]:
                text += f"### ✅ {t['task']}\n**Lead:** {t['lead']}\n\n{t['details']}\n\n**📌 Output:** {t['output']}\n\n"
            text += "\n**💡 Key Tip:** GPP training is the pre-requisite for GRC. Use ASRLM's 17 Gender Modules — focus on Modules 1–8 in Year 1."
            return text

    if "phase 3" in query or "operationalisation" in query or "operational" in query:
        p = get_phase_data(3)
        if p:
            text = f"## 📍 Phase 3: {p['title']} ({p['timeline']})\n\n"
            for t in p["tasks"]:
                text += f"### ✅ {t['task']}\n**Lead:** {t['lead']}\n\n{t['details']}\n\n**📌 Output:** {t['output']}\n\n"
            text += "\n**💡 Key Tip:** The GRC space should be accessible and welcoming. Display the referral directory prominently — it's the most-used resource."
            return text

    if "phase 4" in query or "case management" in query or "equal" in query.upper():
        p = get_phase_data(4)
        if p:
            text = f"## 📍 Phase 4: {p['title']} ({p['timeline']})\n\n"
            for t in p["tasks"]:
                text += f"### ✅ {t['task']}\n**Lead:** {t['lead']}\n\n{t['details']}\n\n**📌 Output:** {t['output']}\n\n"
            text += "\n**💡 Key Tip:** Enter cases in EQUAL within 24 hours. The first 5-10 cases are critical for building the Facilitator's confidence. Accompany them on first referrals."
            return text

    if "phase 5" in query or "convergence" in query or "sustainability" in query or "dlcc" in query.upper():
        p = get_phase_data(5)
        if p:
            text = f"## 📍 Phase 5: {p['title']} ({p['timeline']})\n\n"
            for t in p["tasks"]:
                text += f"### ✅ {t['task']}\n**Lead:** {t['lead']}\n\n{t['details']}\n\n**📌 Output:** {t['output']}\n\n"
            text += "\n**💡 Key Tip:** Start Gender Fund conversations early — don't wait until Month 12. DMF (coal mining) and tea estate CSR are promising Tinsukia-specific sources."
            return text

    # Department-specific queries
    for d in PLAN_DATA["departments"]:
        if d["name"].lower().split("/")[0].strip() in query or d["name"].lower() in query:
            return (
                f"## 🏛️ {d['name']}\n\n"
                f"**Priority:** {d['priority']}\n\n"
                f"**🔷 C3 DC Action:** {d['dc_action']}\n\n"
                f"**🟣 DMMU Action:** {d['dmmu_action']}"
            )

    # Monitoring indicators
    if any(w in query for w in ["indicator", "target", "monitor", "kpi", "tracking"]):
        text = "## 📊 Year 1 Monitoring Indicators\n\n"
        for key, val in PLAN_DATA["monitoring_indicators"].items():
            label = key.replace("_", " ").title()
            text += f"- **{label}:** {val}\n"
        text += f"\n**Budget:** {PLAN_DATA['year1_budget']}"
        return text

    # Stakeholder mapping
    if "stakeholder" in query or "who to meet" in query:
        return (
            "## 🔷 Key Stakeholders to Map\n\n"
            "Based on Phase 1 of the plan, meet these stakeholders:\n\n"
            "1. **DMMU Head** — Overall ASRLM district lead\n"
            "2. **All 7 BPMs** (Block Programme Managers) — Block-level ASRLM\n"
            "3. **District Collector Office** — DLCC chair, administrative backing\n"
            "4. **SP / Mahila Thana** — Police, Zero FIR, DIR referrals\n"
            "5. **WCD CDPO** — Child development, OSC linkage\n"
            "6. **DLSA** — Legal aid, para-legal volunteers\n"
            "7. **OSC (Sadiya)** — Crisis shelter referrals\n"
            "8. **NHM District Officer** — Health convergence, ASHA network\n\n"
            "Also identify: active CLFs, existing GPPs, VO-SACs, and informal community "
            "structures in tea estates (estate management, ASHA/AWW clusters)."
        )

    # Anaemia / Health convergence
    if "anaemia" in query or "health" in query or "nutrition" in query:
        return (
            "## 🩸 Anaemia & Health Convergence\n\n"
            f"**Tinsukia's anaemia burden:** 62.3% of women — a key priority.\n\n"
            "**Convergence actions:**\n"
            "- Co-design ASHA–GRC referral protocol for anaemia + IPV cases\n"
            "- Link GRC to AWW + ASHA networks in tea belts\n"
            "- Facilitate NHM district nodal officer at DLCC\n"
            "- Nutrition counselling integrated with GRC services\n\n"
            "**Tea belt focus:** These communities have the highest anaemia rates "
            "and least access to health services. Prioritize them in outreach."
        )

    # School dropouts / Education
    if "dropout" in query or "education" in query or "school" in query:
        return (
            "## 📚 Education & School Dropouts\n\n"
            f"**Tinsukia's challenge:** 14,523 dropouts (61.7%), with girls hit hardest by school mergers.\n\n"
            "**Convergence actions:**\n"
            "- Link GRC with BEOs to receive dropout alerts\n"
            "- Focus on Class 6–8 transition — biggest enrolment loss point\n"
            "- Run awareness campaigns in schools\n"
            "- Include education dept in DLCC agenda\n\n"
            "**💡 Tip:** School Management Committees (SMCs) can be alert sources for the GRC."
        )

    # Domestic violence
    if "domestic" in query or "violence" in query or "gbv" in query or "case" in query:
        return (
            "## ⚖️ Domestic Violence & Case Management\n\n"
            f"**66.4% of gender crimes in Tinsukia are domestic violence.**\n\n"
            "**GRC role:**\n"
            "- Receive and document cases with confidentiality\n"
            "- Refer to OSC, DLSA, Police, Health as needed\n"
            "- Maintain minimum 2 GRC Open Days per week\n"
            "- Enter all cases in EQUAL MIS within 24 hours\n\n"
            "**Referral pathway:**\n"
            "1. Case intake at GRC\n"
            "2. Assessment & counselling\n"
            "3. Referral to appropriate service\n"
            "4. Follow-up & case closure\n"
            "5. Documentation in EQUAL\n\n"
            "**Build trust first** — low formal crime reporting means many cases "
            "may not come initially. Community outreach is essential."
        )

    # Budget / Fund
    if "budget" in query or "fund" in query or "₹" in query or "money" in query or "finance" in query:
        return (
            "## 💰 Budget & Gender Fund\n\n"
            f"**Year 1 setup:** {PLAN_DATA['year1_budget']}\n\n"
            "**Gender Fund sustainability:**\n"
            "- Open Gender Fund bank account before ASRLM's 3-year O&M support ends\n"
            "- Present at CLF AGM with projected amounts\n"
            "- Explore **DMF (District Mineral Foundation)** — Tinsukia has coal mining\n"
            "- Consider **tea estate CSR** funding for GRC activities\n"
            "- Get at least 1 SHG contribution round completed in Year 1\n\n"
            "**💡 Start Gender Fund conversations in Phase 3, not Phase 5!**"
        )

    # Tea estates
    if "tea" in query or "estate" in query:
        return (
            "## 🍵 Tea Estate Focus\n\n"
            "**Why it matters:** Tea estates create unique access barriers. "
            "Communities include Motok, Moran, and Tea Tribe populations.\n\n"
            "**Key actions:**\n"
            "- Include tea estate VO-SACs — they cover highest-risk communities\n"
            "- Ensure tea estate community representation in NXK\n"
            "- Distribute IEC in Sadri and local dialects\n"
            "- Co-locate GRC awareness with ASHA/AWW cluster meetings\n"
            "- Explore tea estate CSR for GRC sustainability\n\n"
            "**Multilingual IEC is essential** — not just Assamese."
        )

    # If nothing specific matched, give a helpful summary
    return (
        "I can help you implement the C3 × ASRLM Tinsukia Action Plan. "
        "Here's what you can ask me about:\n\n"
        "1. **Phases 1–5** — Detailed breakdown of each phase's tasks and outputs\n"
        "2. **Departments** — NHM, Education, WCD, Police, DLSA, PRI\n"
        "3. **Monitoring** — Year 1 targets and indicators\n"
        "4. **Specific topics** — Anaemia, school dropouts, domestic violence, tea estates\n"
        "5. **Stakeholders** — Who to meet and what to discuss\n"
        "6. **Budget & Gender Fund** — Funding sources and sustainability\n\n"
        "**Try asking:**\n"
        "- \"What should I do in Phase 1?\"\n"
        "- \"How do I work with the Health department?\"\n"
        "- \"Tell me about the monitoring targets\"\n"
        "- \"How to handle domestic violence cases?\"\n"
        "- \"What's the plan for tea estates?\""
    )


# ─── SIDEBAR ───────────────────────────────────────────────────────────────

with st.sidebar:
    st.image("https://img.icons8.com/fluency/96/handshake.png", width=80)
    st.markdown("## C3 × ASRLM")
    st.markdown("### Tinsukia Action Plan")
    st.markdown(f"**Coordinator:** {PLAN_DATA['coordinator']}")
    st.markdown(f"**Stage:** {PLAN_DATA['stage']}")
    st.markdown(f"**Horizon:** {PLAN_DATA['horizon']}")

    st.divider()

    mode = st.radio(
        "AI Mode",
        ["🌐 Online (OpenAI)", "💻 Offline (Built-in)"],
        index=1,
        help="Online mode requires OPENAI_API_KEY env var",
    )

    has_key = bool(os.environ.get("OPENAI_API_KEY", ""))
    ai_mode = "online" if (mode.startswith("🌐") and has_key) else "offline"

    if mode.startswith("🌐") and not has_key:
        st.info(
            "💡 Set `OPENAI_API_KEY` environment variable to use online mode. "
            "Using offline mode."
        )

    st.divider()
    st.markdown("### Quick Navigation")
    nav = st.radio(
        "Go to",
        ["💬 AI Assistant", "📋 Action Plan", "📊 Dashboard", "🏛️ Departments", "📝 Case Tool"],
        label_visibility="collapsed",
    )

    st.divider()
    st.caption("C3 (Centre for Catalyzing Change) × ASRLM Assam · 2026")


# ─── PAGE: AI ASSISTANT ────────────────────────────────────────────────────

if nav == "💬 AI Assistant":
    st.title("💬 AI Implementation Assistant")
    st.markdown(
        "Ask questions about the Tinsukia Action Plan — get instant, grounded answers "
        "to help you implement each phase."
    )

    # Initialize chat history
    if "messages" not in st.session_state:
        st.session_state.messages = [
            {
                "role": "assistant",
                "content": (
                    "👋 **Namaste!** I'm your AI assistant for the C3 × ASRLM Tinsukia "
                    "Action Plan. Ask me anything about implementation!\n\n"
                    "*Try: \"What's in Phase 2?\" or \"How do I work with the Health department?\"*"
                ),
            }
        ]

    # Display chat history
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    # Chat input
    if prompt := st.chat_input("Ask about the action plan..."):
        # Add user message
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        # Generate response
        with st.chat_message("assistant"):
            with st.spinner("Thinking..." if ai_mode == "online" else ""):
                response = generate_ai_response(prompt, mode=ai_mode)
                st.markdown(response)
        st.session_state.messages.append({"role": "assistant", "content": response})

    # Clear chat button
    if len(st.session_state.messages) > 1:
        if st.button("🗑️ Clear conversation"):
            st.session_state.messages = [
                {
                    "role": "assistant",
                    "content": "👋 Chat cleared. Ask me anything about the action plan!",
                }
            ]
            st.rerun()


# ─── PAGE: ACTION PLAN ─────────────────────────────────────────────────────

elif nav == "📋 Action Plan":
    st.title("📋 Tinsukia Action Plan — Phase Navigator")
    st.markdown("Browse the full plan, track implementation progress.")

    tab_names = [f"Phase {p['phase']}: {p['title']}" for p in PLAN_DATA["phases"]]
    tabs = st.tabs(tab_names)

    for idx, phase in enumerate(PLAN_DATA["phases"]):
        with tabs[idx]:
            col1, col2 = st.columns([3, 1])

            with col1:
                st.subheader(f"📍 Phase {phase['phase']}: {phase['title']}")
                st.caption(f"⏱️ **Timeline:** {phase['timeline']}")

                progress_key = f"phase_{phase['phase']}_progress"
                if progress_key not in st.session_state:
                    st.session_state[progress_key] = 0

                for i, task in enumerate(phase["tasks"]):
                    task_key = f"phase{phase['phase']}_task{i}"
                    if task_key not in st.session_state:
                        st.session_state[task_key] = False

                    done = st.checkbox(
                        f"**{task['task']}** — *{task['lead']}*",
                        key=task_key,
                    )
                    if done:
                        with st.expander("📝 Details & Output"):
                            st.markdown(f"**Details:** {task['details']}")
                            st.markdown(f"**📌 Output:** {task['output']}")
                    else:
                        with st.expander("📖 View details"):
                            st.markdown(f"**Details:** {task['details']}")
                            st.markdown(f"**📌 Output:** {task['output']}")

                # Update progress
                tasks = phase["tasks"]
                checked = sum(
                    1 for i in range(len(tasks)) if st.session_state.get(f"phase{phase['phase']}_task{i}", False)
                )
                st.session_state[progress_key] = int((checked / len(tasks)) * 100) if tasks else 0

            with col2:
                prog = st.session_state[progress_key]
                st.metric("Progress", f"{prog}%")
                st.progress(prog / 100)
                done_count = sum(1 for j in range(len(phase['tasks'])) if st.session_state.get(f"phase{phase['phase']}_task{j}", False))
                st.caption(f"{done_count}/{len(phase['tasks'])} tasks done")

                if idx < len(PLAN_DATA["phases"]) - 1:
                    st.divider()
                    next_phase = PLAN_DATA["phases"][idx + 1]
                    st.info(f"**Next:** Phase {next_phase['phase']} — {next_phase['title']}")
                    st.caption(f"⏱️ {next_phase['timeline']}")

    st.divider()
    # Overall progress
    total_tasks = sum(len(p["tasks"]) for p in PLAN_DATA["phases"])
    total_done = sum(
        1 for p in PLAN_DATA["phases"]
        for i in range(len(p["tasks"]))
        if st.session_state.get(f"phase{p['phase']}_task{i}", False)
    )
    overall_pct = int((total_done / total_tasks) * 100) if total_tasks else 0

    cols = st.columns(4)
    cols[0].metric("Overall Progress", f"{overall_pct}%")
    cols[1].metric("Tasks Completed", f"{total_done}/{total_tasks}")
    cols[2].metric("Active Phase", f"Phase {min(5, (total_done // 3) + 1)}")
    cols[3].metric("GRC Target", PLAN_DATA["monitoring_indicators"]["grcs_set_up"])

    st.progress(overall_pct / 100)


# ─── PAGE: DASHBOARD ──────────────────────────────────────────────────────

elif nav == "📊 Dashboard":
    st.title("📊 Tinsukia District Dashboard")
    st.markdown("Key indicators and monitoring data for the action plan.")

    # District Snapshot
    st.subheader("🏙️ District Situation Snapshot")
    cols = st.columns(4)
    sit = PLAN_DATA["situation"]
    cols[0].metric("🚺 Female Literacy", sit["female_literacy"])
    cols[1].metric("🩸 Women with Anaemia", sit["women_with_anaemia"])
    cols[2].metric("📚 School Dropouts", sit["school_dropouts"])
    cols[3].metric("💍 Child Marriage Rate", sit["child_marriage_rate"])

    cols2 = st.columns(4)
    cols2[0].metric("🏥 Institutional Deliveries", sit["institutional_deliveries"])
    cols2[1].metric("📊 Secondary Enrolment", sit["secondary_enrolment"])
    cols2[2].metric("⚖️ DV % of Gender Crimes", sit["domestic_violence_pct"])
    cols2[3].metric("🏘️ CD Blocks", str(sit["cd_blocks"]))

    # Context Cards
    st.subheader("📍 Tinsukia-Specific Context")
    ctx_cols = st.columns(len(PLAN_DATA["context"]))
    for i, (key, val) in enumerate(PLAN_DATA["context"].items()):
        label = key.replace("_", " ").title()
        ctx_cols[i].info(f"**{label}**\n\n{val}")

    # Monitoring Indicators
    st.subheader("🎯 Year 1 Monitoring Targets")
    mon_cols = st.columns(4)
    mi = PLAN_DATA["monitoring_indicators"]
    for i, (key, val) in enumerate(mi.items()):
        label = key.replace("_", " ").title()
        mon_cols[i % 4].metric(label, val)

    # Phase Timeline
    st.subheader("🗓️ Phase Timeline & Milestones")
    timeline_data = []
    for p in PLAN_DATA["phases"]:
        timeline_data.append({
            "Phase": f"Phase {p['phase']}",
            "Title": p["title"],
            "Timeline": p["timeline"],
            "Tasks": len(p["tasks"]),
        })
    st.dataframe(timeline_data, use_container_width=True, hide_index=True)

    # Budget
    st.subheader("💰 Budget Overview")
    st.info(f"**Year 1 Setup & O&M:** {PLAN_DATA['year1_budget']}")
    st.markdown(
        "**Sustainability sources to explore:**\n"
        "- DMF (District Mineral Foundation) — Tinsukia has coal mining\n"
        "- Tea estate CSR funding\n"
        "- SHG member contributions to Gender Fund\n"
        "- ASRLM 3-year O&M support"
    )

    # Quick Reference
    with st.expander("📖 Full Plan Reference — Who Does What"):
        st.markdown("""
        | Role | Responsibilities |
        |------|------------------|
        | 🔷 **C3 DC (Romario Gogoi)** | Ground planning, stakeholder mapping, training facilitation, documentation, monitoring |
        | 🔶 **C3 State Team** | Technical handholding, training content, advocacy, cross-district learning, EQUAL orientation |
        | 🟣 **Tinsukia DMMU (ASRLM)** | Identify BPMs, select Nodal CLFs, fund release, DLCC coordination, EQUAL oversight |
        """)


# ─── PAGE: DEPARTMENTS ────────────────────────────────────────────────────

elif nav == "🏛️ Departments":
    st.title("🏛️ Line Department Convergence")
    st.markdown("Tinsukia-specific convergence actions for each department.")

    for d in PLAN_DATA["departments"]:
        with st.expander(f"**{d['name']}** — {d['priority'][:60]}..."):
            col1, col2 = st.columns(2)
            with col1:
                st.markdown(f"**🔷 C3 DC Action:**\n{d['dc_action']}")
            with col2:
                st.markdown(f"**🟣 DMMU Action:**\n{d['dmmu_action']}")

    st.divider()
    st.subheader("🔗 Referral Directory Builder")
    st.markdown("Use this checklist to build your referral directory:")

    referrals = [
        "NHM — ASHA–GRC referral protocol for anaemia + IPV",
        "Education — BEO dropout alert link",
        "Police — Zero FIR / DIR / Women Help Desk protocol",
        "WCD — GRC–OSC warm handoff to Sadiya OSC",
        "DLSA — Quarterly legal literacy camps",
        "PRI — Elected women members as NXK members",
    ]

    for i, ref in enumerate(referrals):
        st.checkbox(ref, key=f"ref_{i}")

    referral_count = sum(1 for i in range(len(referrals)) if st.session_state.get(f"ref_{i}", False))
    if referral_count > 0:
        st.success(f"✅ {referral_count}/{len(referrals)} referral linkages tracked")


# ─── PAGE: CASE TOOL ──────────────────────────────────────────────────────

elif nav == "📝 Case Tool":
    st.title("📝 GRC Case Documentation Helper")
    st.markdown(
        "Document cases for EQUAL MIS entry. This helps standardize intake "
        "and ensures you capture all required fields."
    )

    with st.form("case_form"):
        st.subheader("Case Intake Form")

        col1, col2 = st.columns(2)
        with col1:
            case_id = st.text_input("Case ID", placeholder="GRC-TSK-001")
            date = st.date_input("Date of Intake", datetime.now())
            client_age = st.number_input("Age", min_value=0, max_value=120, step=1)
        with col2:
            block = st.selectbox("Block", ["Choose...", "Block 1", "Block 2", "Block 3", "Block 4", "Block 5", "Block 6", "Block 7"])
            clf_name = st.text_input("CLF Name")
            village = st.text_input("Village / Tea Estate")

        st.subheader("Case Details")
        case_type = st.selectbox(
            "Type of Case",
            [
                "Domestic Violence",
                "Child Marriage",
                "Dowry Harassment",
                "Sexual Harassment",
                "Property Rights",
                "Legal Awareness",
                "Health Referral (Anaemia)",
                "Education (Dropout)",
                "Other",
            ],
        )
        description = st.text_area("Brief Description of the Case", height=100)
        services_needed = st.multiselect(
            "Services Needed",
            [
                "Counselling",
                "Police/FIR Referral",
                "OSC Shelter Referral",
                "DLSA Legal Aid",
                "Health/Medical",
                "Nutrition Counselling",
                "Education Liaison",
                "Other",
            ],
        )
        referred_to = st.text_input("Referred To (Department/Agency)", placeholder="e.g., Mahila Thana, Sadiya OSC, DLSA")
        follow_up_date = st.date_input("Follow-up Date")

        submitted = st.form_submit_button("📋 Generate Case Summary", use_container_width=True)

    if submitted:
        st.success("✅ Case documented for EQUAL MIS entry!")
        st.subheader("📄 Case Summary")

        services_str = ", ".join(services_needed) if services_needed else "TBD"
        summary = f"""**Case ID:** {case_id or 'Auto-generated'}
**Date:** {date}
**Block:** {block} | **CLF:** {clf_name or '—'} | **Location:** {village or '—'}
**Age:** {client_age}
**Case Type:** {case_type}
**Description:** {description or '—'}

**Services Required:** {services_str}
**Referred To:** {referred_to or '—'}
**Follow-up:** {follow_up_date}

*⚠️ Ensure entry in EQUAL MIS within 24 hours. Maintain confidentiality.*"""
        st.markdown(summary)

        st.download_button(
            "📥 Download Case Summary",
            summary,
            file_name=f"case_{case_id or 'draft'}_{date}.md",
            mime="text/markdown",
        )

    # Tips
    with st.expander("💡 Tips for Case Documentation"):
        st.markdown("""
        **Best Practices:**
        - Enter cases in EQUAL within **24 hours** of receipt
        - Maintain strict **confidentiality** — use case IDs, not names
        - Document the **referral pathway** clearly
        - Schedule **follow-up** within 7–14 days
        - Flag **complex cases** to C3 DC for co-review
        - Accompany the GRC Facilitator on **first 5–10 referrals**
        """)


# ─── FOOTER ───────────────────────────────────────────────────────────────

st.divider()
st.caption(
    "**C3 (Centre for Catalyzing Change) × ASRLM Assam · Tinsukia District Action Plan 2026**  |  "
    "Built with Streamlit · AI-powered implementation assistant"
)
