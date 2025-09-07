from langchain_core.prompts import PromptTemplate

#template
template = PromptTemplate(
    template="""
summarize the paper titled"{paper_input}"with following specification:
Explanation Style:{style_input}
Explanation Length:{length_input}
1.Mathematical Details:Include mathematical equations if present
2.Analogies:Use relatable analogies
If certain infomation not available in paper, respond with :"Insufficient Info" instead of guessing
""",
input_variables=['paper_input','style_input','length_input'],
validate_template= True

)
template.save('template.json')
