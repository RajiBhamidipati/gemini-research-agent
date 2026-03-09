content = open("research_planner_executor_agent.py").read()
old = """                i = wait_for_completion(client, i.id)
                st.session_state.research_id, st.session_state.research_text = i.id, get_text(i.outputs) or f"Status: {i.status}\""""
new = """                i = client.interactions.create(
                    model="gemini-2.5-pro",
                    input=f"Research these tasks thoroughly with sources:\\n\\n" + "\\n\\n".join(selected),
                    previous_interaction_id=st.session_state.plan_id,
                    store=True
                )
                st.session_state.research_id, st.session_state.research_text = i.id, get_text(i.outputs) or f"Status: {i.status}\""""
open("research_planner_executor_agent.py", "w").write(content.replace(old, new))
print("Done")
