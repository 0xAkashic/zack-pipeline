# Project
3D animated Shorts pipeline (Zack D. Films style). No local Blender.
Rendering runs on GitHub Actions with headless Blender (bpy).

# Rules
- Read STYLE_GUIDE.md, STYLE_PROFILE.json and MISTAKES.md before every task.
- Study examples/ and copy their structure, never their story.
- Output scenes only in scenes.json format.
- Every shot: one action, one camera move, 0.7-6 seconds (median ~1.8s).
- Run: python validate_scenes.py before telling me it is done.
- Never change render.yml without telling me why.
- If something will not work on Termux or free tier, say so. Do not guess.

# Workflow
1. Write 10 hooks, I pick one.
2. Write 30s script, then shot-list, then scenes.json.
3. Validate, fix failures, commit and push.
4. I run the Render workflow.
