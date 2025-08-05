import uuid
from utils.messagesUtil import MessagesUtil
from service.llmService import LLMService

class MessageService:
    def __init__(self):
        self.messageUtil = MessagesUtil()
        self.llmService = LLMService()

    def process_message(self, message):
        if self.messageUtil.isBankSms(message):  # ✅ Fixed condition
            expense_data = self.llmService.runLLM(message)

            # ✅ Generate event ID
            event_id = f"event-{uuid.uuid4()}"
            expense_data.event_id=event_id

            return expense_data
        else:
            return None
