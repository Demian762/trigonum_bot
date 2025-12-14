import asyncio
from typing import Iterable, Union
import parameters as params

MessagePayload = Union[str, Iterable[str]]


async def send_messages(target, messages: MessagePayload, delay_seconds: float = params.MESSAGE_DELAY_SECONDS) -> None:
    if isinstance(messages, str):
        await target.send(messages)
        return

    for msg in messages:
        await target.send(msg)
        if delay_seconds > 0:
            await asyncio.sleep(delay_seconds)


async def send_messages_direct(client, channel_name: str, messages: MessagePayload, delay_seconds: float = params.MESSAGE_DELAY_SECONDS) -> None:
    channel = client.get_channel(channel_name)
    if not channel and channel_name:
        await client.join_channels([channel_name])
        channel = client.get_channel(channel_name)

    if channel:
        await send_messages(channel, messages, delay_seconds)
