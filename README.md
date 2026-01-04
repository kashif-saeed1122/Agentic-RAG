# LangGraph Practice - Multi-Tool AI Agent

A LangGraph-based AI agent that demonstrates building intelligent systems with multiple integrated tools. This project uses state graphs and tool orchestration to handle guest information retrieval, weather queries, hub statistics, and web search.

## Features

- 🤖 **Multi-Tool Agent**: Integrates multiple tools for different tasks
  - Guest Information Retrieval
  - Weather Information
  - Hugging Face Hub Statistics
  - Web Search (DuckDuckGo)
- 🧠 **LLM Integration**: Built with Hugging Face endpoints and LangChain
- 📊 **State Management**: Uses LangGraph for sophisticated message flow control
- 🔄 **Tool Orchestration**: Intelligent routing between different tools based on user queries

## Prerequisites

- Python 3.8+
- Hugging Face API token
- pip

## Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/langgraph-practice.git
cd langgraph-practice
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Set up environment variables:
```bash
cp .env.example .env
# Edit .env and add your Hugging Face API token
```

## Usage

Run the main application:
```bash
python app.py
```

## Project Structure

```
├── app.py                      # Main application with LangGraph workflow
├── data_loading.py             # Dataset loading utilities
├── retrieval_tool.py           # Guest information retrieval tool
├── weather_tool.py             # Weather information tool
├── hub_stats_tool.py           # GitHub hub statistics tool
├── requirements.txt            # Project dependencies
└── unit3-invitees/            # Sample invitee dataset
```

## Key Components

### App.py
The main orchestration file that:
- Initializes the Hugging Face LLM
- Defines tool schemas
- Builds the LangGraph workflow
- Manages message flow and tool execution

### Tools

- **Guest Info Tool**: Retrieves guest details from the invitees dataset
- **Weather Tool**: Fetches current weather for specified locations
- **Hub Stats Tool**: Gets GitHub repository statistics
- **Search Tool**: Performs web searches using DuckDuckGo

## Contributing

We welcome contributions! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines on:
- How to submit issues
- How to propose features
- Pull request process
- Code style standards

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Community

- **Issues**: Report bugs and request features via GitHub Issues
- **Discussions**: Join discussions for questions and ideas
- **Pull Requests**: Contributions are welcome from the community

## Support

If you encounter any issues or have questions:
1. Check existing GitHub Issues
2. Create a new Issue with detailed information
3. Include Python version, OS, and error messages

## Roadmap

- [ ] Add more LLM provider support
- [ ] Implement conversation memory
- [ ] Add unit and integration tests
- [ ] Improve error handling and logging
- [ ] Create example notebooks

## Acknowledgments

- Built with [LangGraph](https://github.com/langchain-ai/langgraph)
- Powered by [LangChain](https://github.com/langchain-ai/langchain)
- LLM from [Hugging Face](https://huggingface.co/)

---

**Made with ❤️ by the community**
