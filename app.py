import streamlit as st
import tempfile

from langchain_community.document_loaders import PyPDFLoader
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_groq import ChatGroq
from tavily import TavilyClient

def normalize_text(text: str) -> str:
    return (
        text.replace("’", "'")
            .replace("‘", "'")
            .replace("“", '"')
            .replace("”", '"')
    )

st.set_page_config(page_title="Fact Checker", layout="wide")
st.title("Fact Checking Web App")

uploaded_file = st.file_uploader("Upload a PDF document", type=["pdf"])

llm = ChatGroq(
    api_key=st.secrets["GROQ_API_KEY"],
    model="llama-3.1-8b-instant",
    temperature=0
)

tavily = TavilyClient(api_key=st.secrets["TAVILY_API_KEY"])


claim_prompt = PromptTemplate(
    input_variables=["text"],
    template="""
Extract factual claims involving:
- numbers
- dates
- statistics
- financial figures
- technical specifications

Return ONLY a numbered list.
Each item must be ONE factual claim.
No explanations.

Example:
1. India’s GDP was $3.4 trillion in 2023.
2. Apple’s market cap crossed $3 trillion in 2024.

TEXT:
{text}
"""
)

verify_prompt = PromptTemplate(
    input_variables=["claim", "evidence"],
    template="""
Claim: {claim}

Live web evidence:
{evidence}

Classify the claim as:
- Verified
- Inaccurate
- False

Explain briefly and cite sources.
"""
)

if uploaded_file:

    with tempfile.NamedTemporaryFile(delete=False) as tmp:
        tmp.write(uploaded_file.read())
        loader = PyPDFLoader(tmp.name)
        pages = loader.load()

    text = normalize_text("\n".join(p.page_content for p in pages))


    with st.spinner("Extracting claims..."):
        extract_chain = claim_prompt | llm | StrOutputParser()
        claims_raw = extract_chain.invoke({"text": text})

    claims = []
    for line in claims_raw.splitlines():
        line = normalize_text(line.strip())
        if len(line) > 2 and line[0].isdigit() and line[1] == ".":
            claims.append({"claim": line.split(".", 1)[1].strip()})

    if not claims:
        st.warning("No verifiable factual claims found in this document.")
        st.stop()


    st.subheader("Verification Results")

    for idx, item in enumerate(claims, 1):
        claim = item["claim"]

        with st.spinner(f"Verifying claim {idx}..."):
            search = tavily.search(query=claim, max_results=5)

            evidence = "\n".join(
                f"{r['title']} - {r['url']}"
                for r in search.get("results", [])
            )

            verify_chain = verify_prompt | llm | StrOutputParser()
            verdict = verify_chain.invoke({
                "claim": claim,
                "evidence": evidence
            })

        st.markdown(f"### Claim {idx}")
        st.write(f"**Claim:** {claim}")
        st.write(verdict)
        st.divider()
