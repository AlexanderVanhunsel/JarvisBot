from pydantic import Field, BaseModel, field_validator
from typing import Literal

MAXCONTENT = 4000
MAXMESSAGE = 50


##########################################################################
#                                ZENDKANT                                #
##########################################################################
#een klasse voor één bericht
#1) roles: user/assistent (geen systeem; moet geweigerd worden)
#2) content: str, niet leeg en maximumlengte (tip: Field())
class Message(BaseModel):
    """geven een 422 ERROR als die niet voldoen aan deze eisen"""
    role: Literal["user","assistant"]
    content: str = Field(min_length=1, max_length=MAXCONTENT)

#een klasse voor de request
# 1) lijst messages
# 2) minstens 1 bericht en max. aantal
# 3) laatste bericht moet user role hebben -> validator nodig
class ChatRequest(BaseModel):
    messages: list[Message] = Field(min_length=1,max_length=MAXMESSAGE)

    """@field_validator: zodat je een eigen regel mag schrijven"""
    @field_validator("messages")
    @classmethod
    def lastMessageUser(cls, messages: list[Message]) -> list[Message]:
        if messages[-1].role != "user":
            raise ValueError("last message is not from User")
        return messages
    
##########################################################################
#                                ONTVANG                                 #
##########################################################################

class Usage(BaseModel):
    promptTokens: int
    completionTokens: int
    totalTokens: int


class ChatResponse(BaseModel):
    message: Message
    model: str
    usage: Usage | None = None
