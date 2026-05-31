import discord
import asyncio
import requests
import os
from dotenv import load_dotenv

Channel_id = 1510682491898298479

class Client(discord.Client):
    async def on_ready(self):
        print(f"Logged in as {self.user}")
        await self.send_first_message()

    async def send_first_message(self):
        channel = self.get_channel(Channel_id)
        message = await channel.send("Hello world")
        await self.update_message(channel, message)

    async def update_message(self, channel, message):
        while True:
            asyncio.sleep(1.0)
            await message.edit(content = f"{self.get_starblast_servers_data()}")

    def get_starblast_servers_data(self):
        datas = requests.get("https://starblast.io/simstatus.json")
        datas = datas.json()
        eu_servers = []
        for data in datas:
            server_info = []
            if data["location"] == "Europe":
                for ServerData in data["systems"]:
                    server_info.append(ServerData["name"])
                    server_info.append(ServerData["mode"])
                    server_info.append(ServerData["players"])
                    server_info.append(ServerData["time"])
                    mess = self.get_message(server_info)
                    eu_servers.append(mess)
                    server_info = []
        return eu_servers
    
    def get_message(self, message):
        message = (
           f"**Server** : {message[0]}" 
           f"**Mode** : {message[1]}"
           f"**Players** : {message[2]}"
           f"**Time** : {message[3]} "
        )
        return message







intents = discord.Intents.default()
intents.message_content = True

client = Client(intents=intents)
client.run(os.getenv("TOKEN"))