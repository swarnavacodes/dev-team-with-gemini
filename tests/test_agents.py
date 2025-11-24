import unittest
from unittest.mock import MagicMock, patch
from agents.researcher import ResearcherAgent
from agents.senior_dev import SeniorDevAgent
from agents.developer import DeveloperAgent
from agents.qe import QEAgent

class TestAgents(unittest.TestCase):
    @patch('agents.base_agent.LLMClient')
    def test_researcher_agent(self, MockLLMClient):
        # Setup mock
        mock_llm = MockLLMClient.return_value
        mock_llm.generate_text.return_value = "Research Report"

        agent = ResearcherAgent()
        result = agent.perform_task("Test Task")
        
        self.assertEqual(result, "Research Report")
        mock_llm.generate_text.assert_called_once()

    @patch('agents.base_agent.LLMClient')
    def test_senior_dev_agent(self, MockLLMClient):
        mock_llm = MockLLMClient.return_value
        mock_llm.generate_text.return_value = "Design Doc"

        agent = SeniorDevAgent()
        result = agent.perform_task("Test Task", context="Research")
        
        self.assertEqual(result, "Design Doc")

    @patch('agents.base_agent.LLMClient')
    def test_developer_agent(self, MockLLMClient):
        mock_llm = MockLLMClient.return_value
        mock_llm.generate_text.return_value = "Code Snippet"

        agent = DeveloperAgent()
        result = agent.perform_task("Test Task", context="Design")
        
        self.assertEqual(result, "Code Snippet")

    @patch('agents.base_agent.LLMClient')
    def test_qe_agent(self, MockLLMClient):
        mock_llm = MockLLMClient.return_value
        mock_llm.generate_text.return_value = "QE Report"

        agent = QEAgent()
        result = agent.perform_task("Test Task", context="Code")
        
        self.assertEqual(result, "QE Report")

if __name__ == '__main__':
    unittest.main()
