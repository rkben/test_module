from __future__ import annotations

from typing import TYPE_CHECKING
from urllib.parse import urlparse

import structlog

from irc.events import RECV_PrivMsg
from module_context import ModuleContext, handler

if TYPE_CHECKING:
    pass

logger = structlog.get_logger()

class Module:
    def __init__(self, ctx: ModuleContext) -> None:
        self.ctx = ctx

    @handler("PRIVMSG")
    async def handle(self, message: str) -> None:
        msg = RECV_PrivMsg(message)
        if msg.nick == self.ctx.irc.client.nickname:
            return
        if msg.text.startswith(".ping"):
            await self.ctx.irc.msg(msg.to, "pong pang pong pang!")
