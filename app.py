import time
from google.genai import errors
import os

import streamlit as st
from google import genai
from google.genai import types
from pydantic import BaseModel

# Check the current model name in the Gemini API docs and change it here if needed. 
MODEL = "gemini-3.5-flash-lite"

class Feature(BaseModel):
    name: str
    why_it_matters: str
    hours: float


class Block(BaseModel):
    time: str
    goal: str
    owner: str


class Role(BaseModel):
    role: str
    tasks: list[str]


class Risk(BaseModel):
    risk: str
    mitigation: str


class Score(BaseModel):
    criterion: str
    score: int
    reason: str


class Plan(BaseModel):
    pitch: str
    mvp_features: list[Feature]
    cut_list: list[str]
    timeline: list[Block]
    roles: list[Role]
    tech_stack: list[str]
    demo_script: list[str]
    risks: list[Risk]
    judge_scores: list[Score]


def get_key():
    key = os.getenv("GEMINI_API_KEY")
    if key:
        return key
    try:
        return st.secrets["GEMINI_API_KEY"]
    except Exception:
        return None


def build_prompt(problem, team_size, hours, skills):
    return f"""You are a strict hackathon mentor. Plan a project for this event.

Problem statement: {problem}
Team size: {team_size}
Total hours: {hours}
Team skills: {skills}

Hard rules:
- Reserve the final hour for demo rehearsal. No coding in it.
- The sum of mvp_features hours must fit the build time and the team size.
- mvp_features: at most 4. Each must be demoable.
- cut_list: at least 4 tempting features the team must NOT build, with a reason each.
- timeline: blocks that cover all {hours} hours, each with one owner role.
- roles: only roles the team size can actually fill.
- tech_stack: only technologies from the stated team skills unless essential.
- demo_script: 5 to 7 steps, under 3 minutes in total.
- judge_scores: score 1-10 for Innovation, Technical depth, Impact, Demo clarity.
  Be harsh. In each reason, say what would raise the score.
"""


def generate_plan(problem, team_size, hours, skills):
    client = genai.Client(api_key=get_key())
    last_error = None
    for attempt in range(4):
        try:
            resp = client.models.generate_content(
                model=MODEL,
                contents=build_prompt(problem, team_size, hours, skills),
                config=types.GenerateContentConfig(
                    response_mime_type="application/json",
                    response_schema=Plan,
                    temperature=0.4,
                ),
            )
            return resp.parsed
        except errors.ServerError as e:
            last_error = e
            time.sleep(2 ** attempt)
    raise last_error


st.set_page_config(page_title="Hackathon Copilot", page_icon="⏱️", layout="wide")
st.title("⏱️ Hackathon Copilot")
st.caption("Turn a problem statement into a scoped, time-boxed plan you can actually finish.")

with st.form("inputs"):
    problem = st.text_area("Problem statement", height=140)
    c1, c2 = st.columns(2)
    team_size = c1.number_input("Team size", 1, 6, 3)
    hours = c2.number_input("Hours available", 2, 48, 8)
    skills = st.text_input("Team skills", "Python, Flask, Streamlit, Gemini API, JavaScript")
    go = st.form_submit_button("Generate plan")

if go:
    if not problem.strip():
        st.warning("Paste a problem statement first.")
    elif not get_key():
        st.error("Set GEMINI_API_KEY as an environment variable or in Streamlit secrets.")
    else:
        try:
            with st.spinner("Planning..."):
                plan = generate_plan(problem, team_size, hours, skills)
        except Exception as e:
            st.error(f"Generation failed: {e}")
        else:
            st.subheader("One-line pitch")
            st.info(plan.pitch)

            left, right = st.columns(2)
            with left:
                st.subheader("Build this (MVP)")
                for f in plan.mvp_features:
                    st.markdown(f"**{f.name}** ({f.hours}h): {f.why_it_matters}")
                st.subheader("Do NOT build")
                for item in plan.cut_list:
                    st.markdown(f"- {item}")
                st.subheader("Tech stack")
                st.write(", ".join(plan.tech_stack))
            with right:
                st.subheader("Timeline")
                for b in plan.timeline:
                    st.markdown(f"**{b.time}** · {b.goal} _({b.owner})_")
                st.subheader("Roles")
                for r in plan.roles:
                    st.markdown(f"**{r.role}**: " + "; ".join(r.tasks))

            st.subheader("Demo script (under 3 min)")
            for i, step in enumerate(plan.demo_script, 1):
                st.markdown(f"{i}. {step}")

            st.subheader("Risks")
            for r in plan.risks:
                st.markdown(f"- **{r.risk}** → {r.mitigation}")

            st.subheader("Judge simulation (AI estimate, not a real score)")
            for s in plan.judge_scores:
                st.markdown(f"**{s.criterion}: {s.score}/10**. {s.reason}")
