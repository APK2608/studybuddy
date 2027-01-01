@'
# Day 12 - Introduction to n8n

## Objective

Learn visual workflow automation and integrate
public APIs with LLMs using n8n Cloud.

## Concepts Learned

- Triggers: Define when a workflow starts.
- Nodes: Perform individual workflow operations.
- JSON Items: Structured data passed between nodes.
- Expressions: Dynamically access and transform data.
- Credentials: Securely manage API keys.

## StudyBuddy Implementation

Successfully built and executed the following workflow:

Manual Trigger -> HTTP Request -> Edit Fields -> Basic LLM Chain

Connected the Groq Chat Model as an AI sub-node.

## Configuration

- Platform: n8n Cloud
- Data Source: Wikipedia MediaWiki Action API
- Model: qwen/qwen3.8-27b
- Temperature: 0.2
- Maximum Tokens: 300
- Extract Length: 800 characters

## Expressions Used

- {{ $json.query.pages[0].title }}
- {{ $json.query.pages[0].extract.slice(0, 800) }}

## Challenges and Solutions

The original Wikipedia REST API returned a 404 error.
Resolved this by switching to the MediaWiki Action API
and updating the JSON expressions accordingly.

## Results

- Successfully retrieved Wikipedia content.
- Extracted the title and reference material.
- Generated exactly three study bullet points.
- All workflow nodes executed successfully.

## Python vs n8n

Python provides greater programmatic control, while
n8n simplifies AI workflow development through
visual node-based automation.

## Technologies Used

n8n Cloud, Groq, Qwen, REST API, JSON, Expressions.

## Conclusion

Successfully implemented the first visual AI workflow
for StudyBuddy without local model execution.
'@ | Set-Content -Encoding UTF8 daily/day12.md