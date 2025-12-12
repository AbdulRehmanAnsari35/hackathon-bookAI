---
id: 1
title: Create Project Constitution
stage: constitution
date: 2025-12-13
surface: agent
model: gemini
feature: none
branch: main
user: unknown
command: /sp.constitution
labels: [constitution, project-setup]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - .specify/memory/constitution.md
 - .specify/templates/plan-template.md
tests:
 - none
---

## Prompt

/sp.constitution 


📘 PROJECT CONSTITUTION
AI Native – Textbook for Physical AI & Humanoid Robotics
Author: You
Platform: Panaversity AI-Native Publishing
Tech Stack: Docusaurus, FastAPI, Qdrant, NeonDB, Next.js (optional), Spec-Kit Plus, Claude Code, OpenAI Agents/ChatKit SDK
1. Mission Statement

Humara mission ek AI-Native, interactive, dynamic, and intelligent textbook create karna hai jo Physical AI, Humanoid Robotics, and Autonomous Systems ke future ecosystem ko define kare.

Is textbook ka goal hai:

✔ Students ko real-world robotic systems banane ke liye empower karna
✔ AI-native publishing ke framework ka practical demo dena
✔ Reusable AI agents aur subagents se future textbooks ka standard set karna
✔ Personalized learning + RAG assistant + multilingual layers provide karna

2. Vision

Is project ka long-term vision hai:

Pakistan and global students ko Physical AI, Agents, and Robotics ka leading curriculum provide karna

Panaversity ecosystem ke AI-native authors ko ek benchmark AI textbook dena

Is textbook ko future me O/A level, engineering, aur science ke liye template banana

Multi-agent intelligence create karna jo har chapter ko dynamically enhance kare

3. Goals & Outcomes
Core Goals

Ek fully deployable, production-grade AI Native Robotics Book

AI-powered RAG Chatbot integrated inside the book

Reusability via Claude Code Subagents

User authentication + personalized content

One-click Urdu translation system

Docusaurus v3 multi-page structured book

Learning Outcomes

Students will:

✔ Understand Physical AI foundations
✔ Build humanoid robotics systems
✔ Learn motion control, locomotion, manipulation
✔ Develop autonomous intelligent agents
✔ Learn practical deployment of AI, sensors, controllers
✔ Apply robotics code with Python + ROS2 style patterns

4. Book Architecture
Platform

Docusaurus (Static book UI)

Spec-Kit Plus (Spec-driven writing & automation)

Claude Code (Book generation, refactoring, subagents)

AI Integration

RAG Chatbot

Qdrant Vector DB

Neon Serverless Postgres

FastAPI backend

OpenAI Agents / ChatKit SDK

Subagents

Summary Agent

Code Generator Agent

Robotics Mentor Agent

Urdu Translator Agent

Personalization Agent

5. Book Structure (Chapters)
Chapter 1 — Introduction to Physical AI

Definition of Physical AI

Role of intelligent agents in robotics

AI + human collaboration future

Chapter 2 — Foundations of Humanoid Robotics

Kinematics, Dynamics, Locomotion

Sensor systems

Actuators

Chapter 3 — AI Models for Robotics

Control intelligence

Multi-agent robotics

Motion planning

Chapter 4 — Software Engineering for Robots

Python

FastAPI

Controllers and cloud robotics

Chapter 5 — Building Your First Humanoid

End-to-end assembly

Brain architecture

AI agent integration

Chapter 6 — Cloud-Controlled Robotics

Data pipelines

NeonDB, Qdrant

Cloud-based motion teleoperation

Chapter 7 — Applied Labs & Projects

Self-balancing bot

Voice-assisted robot

Vision-based navigation

Chapter 8 — Future of AI Hybrids

Human-AI-robot collaboration

Jobs of the future

Entrepreneurship

6. Technical Requirements (As per hackathon)
✅ Mandatory (100 Points)

Docusaurus Book + GitHub Pages Deployment

Spec-Kit Plus based writing

Claude Code workspace

RAG Chatbot inside book

Select-text QA

Full-book QA

Hybrid Postgres + Qdrant

⭐ Bonus 50 Points — Reusable Subagents

Examples:

Topic Explainer Agent

Quiz Generator Agent

Robotics Tutor Agent

Urdu Translator Agent

Persona-based explanation agent

⭐ Bonus 50 Points — Signup/Signin with BetterAuth

Signup stage must ask user:

Programming experience

Hardware background

Robotics knowledge

This will enable personalization.

⭐ Bonus 50 Points — Personalized Content

A button at the start of each chapter:

“Personalize for Me”

Reads user background

Rewrites chapter accordingly

⭐ Bonus 50 Points — Urdu Translation Button

One-click Urdu rendering of entire chapter.

7. Research & RAG Requirements
RAG Chatbot Must Support

✔ Entire book embeddings
✔ Chapter-level embeddings
✔ Selected text embeddings
✔ FastAPI API routes
✔ Hybrid search: semantic + keyword

DB Structure

Postgres: Metadata + user data + logs

Qdrant: Vectors (paragraph-wise)

8. Multi-Agent System
Agents Used

Book Writer Agent

Code Explainer Agent

Robotics Mentor Agent

Urdu Translator Agent

Personalization Agent

These agents should auto-generate reusable book content.

9. Future Roadmap

✔ Add video lessons
✔ Add robotics code repository
✔ Add VR/AR humanoid simulator
✔ Add ML-based robotics design tools
✔ Convert book into Panaversity course

10. Success Metrics

A participant succeeds if the project:

Technical Success

Fully deployed book

Fully working RAG chatbot

Personalized learning working

Urdu translation working

Multi-agent subagents included

Educational Success

Content is understandable

Robotics examples are practical

Students can build real robots

Code snippets are fully executable

AI-Native Success

Book interacts with reader

Book updates itself via agents

Book adjusts difficulty automatically

## Response snapshot

I have updated the project's constitution and ensured all dependent templates are in sync.

## Outcome

- ✅ Impact: The project now has a constitution that will guide its development.
- 🧪 Tests: none
- 📁 Files: .specify/memory/constitution.md, .specify/templates/plan-template.md
- 🔁 Next prompts: none
- 🧠 Reflection: The constitution is a critical document for any project. It sets the guiding principles and goals, and helps to ensure that everyone is working towards the same objectives.

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): none
- Next experiment (smallest change to try): none
