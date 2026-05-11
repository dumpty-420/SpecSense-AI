import os
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import PydanticOutputParser
from dataset_loader import load_product_catalog, format_catalog_for_prompt
from prompt import specsense_prompt
from schema import SpecSenseResult
from config import GOOGLE_API_KEY

CATALOG_PATH = os.path.join(os.path.dirname(__file__), "dataset.csv")


def build_specsense_chain():
    """Build the SpecSense AI recommendation chain."""
    products = load_product_catalog(CATALOG_PATH)
    catalog_text = format_catalog_for_prompt(products)

    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        temperature=0.2,
        google_api_key=GOOGLE_API_KEY,
    )

    parser = PydanticOutputParser(pydantic_object=SpecSenseResult)

    prompt = specsense_prompt.partial(
        product_catalog=catalog_text,
        format_instructions=parser.get_format_instructions(),
    )

    chain = prompt | llm | parser
    return chain
