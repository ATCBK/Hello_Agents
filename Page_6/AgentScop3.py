async def werewolf_phase(self,round_num:int):
    if not self.werewolfves:
        return None
    
    async with MsgHub(
        self.werewolves,
        enabele_auto_broadcast=True,
        announcement=await self.moderator.announce(
            f"狼人们，请讨论今晚的击杀目标。存活玩家:{
                format_player_list(self.alive_players)}"
        ),
    )as werewolves_hub:
        for _ in range(MAX_DISCUSSIONS_ROUNDS):
            for wolf in self.werewolves:
                await wolf(structured_model=DiscussionModelcn)
                
        werewolves_hub.set_aauto_broadcast(Flase)
        kill_votes=await fanout_pipeline(
            self.werewolves,
            msg=await self.moderator.announce("请选择击杀目标"),
            structured_model=WerewolfkillModelcn,
            enable_gathr=Flase,
            
        )
        