import asyncio
import random
from twitchio.ext import commands
import parameters as params
import utils
import secretos

# Cargar credenciales desde secretos.py
TOKEN = secretos.TWITCH_TOKEN
CLIENT_ID = secretos.TWITCH_CLIENT_ID
CHANNEL = secretos.TWITCH_CHANNEL.lower()
PREFIX = secretos.BOT_PREFIX


class TrigonumBot(commands.Bot):
    def __init__(self):
        super().__init__(
            token=TOKEN,
            client_id=CLIENT_ID,
            prefix=PREFIX,
            initial_channels=[CHANNEL] if CHANNEL else [],
        )
        self.channel_name = CHANNEL
        self._periodic_task: asyncio.Task | None = None
        self._messages = list(params.INTERVAL_MESSAGES)
        random.shuffle(self._messages)
        self._message_index = 0

    async def event_ready(self) -> None:
        print(f'✅ Bot conectado: {self.nick}')
        await self._send_startup_message()
        self._periodic_task = asyncio.create_task(self._periodic_send())

    async def event_message(self, message):
        if message.echo:
            return
        await self.handle_commands(message)

    async def _send_startup_message(self) -> None:
        await utils.send_messages_direct(self, self.channel_name, params.STARTUP_MESSAGE)

    async def _periodic_send(self) -> None:
        while True:
            await asyncio.sleep(params.MESSAGE_INTERVAL_SECONDS)
            if not self._messages:
                continue
            mensaje = self._messages[self._message_index]
            self._message_index = (self._message_index + 1) % len(self._messages)
            await utils.send_messages_direct(self, self.channel_name, mensaje)

    @commands.command(name='hola')
    async def hola(self, ctx: commands.Context) -> None:
        mensaje = f'¡Hola @{ctx.author.name}! 👋'
        await ctx.send(mensaje)

    @commands.command(name='nosotras', aliases=('somos', 'trigonum'))
    async def nosotras(self, ctx: commands.Context) -> None:
        await ctx.send(params.NOSOTRAS)

    @commands.command(name='instagram', aliases=('ig',))
    async def instagram(self, ctx: commands.Context) -> None:
        await ctx.send(params.INSTAGRAM)

    async def close(self) -> None:
        await super().close()


async def main():
    bot = TrigonumBot()
    await bot.start()


if __name__ == '__main__':
    asyncio.run(main())
