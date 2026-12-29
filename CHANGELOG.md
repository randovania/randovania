# Change Log

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/)
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [12.3.0] - 2027-02-??

- Fixed: In a Multiworld session, the Export Game button can no longer be used for abandoned worlds.
- Fixed: In a Multiworld session, when pressing Export Game results in an error, the export dialog no longer opens after the error message.

## [12.2.0] - 2027-01-??

- Fixed: In Door Lock Rando, instances where only one side of the door is excluded from door lock rando, now the entire door will not be randomized.
- Changed: Pickups and hints that are assigned before the main part of the generator now carry weight when the generator decides what to do.
- Changed: The generator no longer considers actions that place multiple pickups when a subset of those pickups is also considered as an action.
- Changed: The generator no longer considers more than one dangerous resource action among options that each reach the same nodes.
- Added: The Spoiler: Pickups tab in the Game Details window now has a view sorted by pickups rather than pickup locations. This view is now the default.
- Changed: The groups in the Spoiler: Pickups tab are now foldable.

### Metroid Fusion
- Changed: The description for Jump Bombjumps now mentions in its trick description that the A-Button needs to be held for the air bombjumps to work.

#### Logic Database

##### Main Deck

- Added: Central Reactor Core: An Intermediate Shinespark from door to Silo Checkpoint to reach Silo Catwalk or Silo Entry.
- Changed: Climbing Habitation Deck Entrance with an Advanced Walljump and Jump extend does not require killing the Fune anymore.
- Added: Habitation Deck Ventilation: A method to get to the top part by using an Advanced Shinespark.

##### Sector 1 (SRX)

- Changed: Hornoad Hole: It's now considered logical to refill your health.

##### Sector 2 (TRO)

- Added: Cathedral: A Beginner Jump Bombjump to break the upper Bomb Block when climbing the room.
- Added: Cathedral: Getting out of the mini-hole from Cathedral Corridor by using a frozen Kihunter with Ludicrous Stand on Frozen Enemies, or by using an Advanced Jump Bombjump.
- Added: Cathedral: In the upper section, climbing from next to the drop to the Bomb Block section by using a frozen Kihunter and  Advanced Stand on Frozen Enemies.
- Changed: Cultivation Station: Breaking the Bomb Blocks from below with a Jump Bomb Jump is now Beginner instead of Intermediate.
- Changed: Cultivation Station: Logic now doesn't expect you to rebreak the upper Bomb Blocks from below if you have already broken them from above.
- Changed: Data Courtyard: Breaking the Bomb Blocks from below with a Jump Bomb Jump is now Beginner instead of Intermediate.
- Added: Overgrown Spire: A way to go from Cloister to Overgrown Checkpoint by using Hi-Jump and freezing Kihunters with Advanced Stand on Frozen Enemies.
- Changed: Overgrown Spire: Climbing from the Save Room to the upper level by freezing the Kihunter and getting up with Hi-Jump or a Walljump now only expects you to freeze the Kihunter instead of also freezing the Reo.
- Added: Oasis Storage: A way to get the item with Bombs, an Intermediate Mid-Air Morph and a Beginner Underwater Wall Jump.
- Changed: Ripper Tower: Getting the item with Space Jump only is now Expert Movement. Having either Screw Attack or a way to freeze the Rippers is now what makes it Advanced Movement.
- Added: Kihunter Hallway: Added a Ludicrous Combat method of killing the Kihunters hitless with only Bombs.
- Changed: Crumble City: Shinesparking halfway across the puzzle has been bumped down from Expert Shinesparking to Advanced.
- Added: Overgrown Spire: Added a way to climb from the bottom level to the middle level by freezing the Kihunters without Hi-Jump, using Intermediate Walljumping and either Advanced Standing on Frozen Enemies or Expert depending on whether Diffusion is used for freezing.

##### Sector 3 (PYR)

- Changed: Sector 3 (PYR) Westbound Glass Tube: Breaking the Bomb Block from below with a Jump Bomb Jump is now Beginner instead of Intermediate.

##### Sector 4 (AQA)

- Changed: Cargo Hold: Breaking the Speed Booster blocks from the left is now trickless if you have Space Jump but no Hi-Jump.

##### Sector 5 (ARC)

- Fixed: Transmutation Trial: Climbing the room using the vanilla methods now requires 2 Missiles instead of 1.
- Added: Transmutation Trial: Added a way to climb the room without Hi-Jump or Walljumps by using an Advanced Stand on Frozen Enemies.
- Changed: Crow's Nest: The Walljump to get up to the Pirate section has been bumped to Walljump Advanced.

##### Sector 6 (NOC)

- Changed: Cavern Save Access: It's now considered logical to refill your health.
- Changed: Entrance Lobby: Climbing up from Westbound Glass Tube now considers whether you have already broken the blocks before.

### Metroid Prime Hunters

- Fixed: A door in Arcterra - Sic Transit locking if events in the room were completed out of order.

## [12.1.0] - 2026-12-01

- Added: In an async race played in teams, every member of a team can now rename their team's worlds.
- Changed: Adjusted how the generator decides on when each player should get progression in a Multiworld.
- Changed: In the Data Visualizer, the "Hint Features"-tab is no longer visible.
- Removed: Intel macOS devices are no longer supported.
- Fixed: In an async race played in teams, the room window now updates immediately for the whole team when someone joins or leaves the team, or when a world is renamed, claimed, unclaimed or abandoned in the team's session.
- Fixed: A failed connection attempt to a game connected via a socket no longer leaves the connection open, which could prevent any further connection until the game was restarted.
- Fixed: Logic no longer falsely optimizes out the easier alternatives when the presence of one resource lessens the amount required of another.
- Fixed: A requirement that needs several resources to be absent is now unmet as soon as the player has any one of them. Previously, it was unmet only when the player had all of them.

### Metroid Dread

#### Logic Database

##### Artaria

- Added: EMMI Zone Hub: Added two trick paths for using Spin Boost to get to the Wave Door from the tunnel left open after breaking the Speed Booster Blocks.
- Added: EMMI Zone Hub: Added Wall Jump (Intermediate) trick to get pickup from door to Ballspark Hallway with Spin Boost and Flash Shift.

##### Cataris

- Added: Green EMMI Introduction: Trick to break the blob from below after destroying the EMMI, by shooting through the open tunnel. Requires Knowledge (Beginner) and Movement (Beginner).
- Added: Green EMMI Introducton: It is now logical to destroy the blob from below after destroying the EMMI using Diffusion Beam without tricks.
- Added: Teleport to Artaria (Red): Climbing the slope puzzle with just Spin Boost using Climb Sloped Surfaces (beginner) and Wall Jump (intermediate) tricks.

### Metroid Fusion

- Added: Cosmetic option to shuffle music either by song type or full shuffle.
- Fixed: Being unable to use Missiles as intended if the player has a multiple of 256.
- Fixed: the liquid-taking-damage sound effect is now playing continously instead of regularly cutting out
- Changed: When an environmental hazard is configured to do 0 damage, then no SFX indicating that you're taking damage will play.
- Changed: When taking damage in cold environments, Samus will now only grunt when taking knockback.
- Fixed: In Sector 2 - Cathedral, there is now an enemy stop block, to stop the Zero from crawling over the door in Door Lock Rando.

#### Logic Database

##### Main Deck

- Added: Operations Deck: A way to reach the Operations Room ledge by doing an Advanced Shinespark from Operations Ventilation.
- Changed: Central Nexus: Destroying the Power Bomb Geron from Nexus Storager now requires Intermediate Movement.
- Fixed: Quarantine Junction: Using Speed Booster to go through the Speed Booster Blocks from Main Elevator Access now doesn't need the Level-0 Keycard in Door Lock Rando.
- Fixed: Arachnus Arena: Going from the upper Item to the door can now be done with Space Jump.
- Fixed: Genesis Speedway: Escaping the room from the item does not need Beginner Wall Jump or a jump upgrade anymore.
- Added: Genesis Speedway: Getting up to the item can now also be done with an Intermediate Jump Bombjump.
- Changed: Central Reactor Core: Going from the Silo Catwalk door to Silo Entry is now trickless if you're able to go back up to Silo Catwalk should you fail the jump.
- Added: Central Reactor Core: It is now possible to get from Silo Tunnel to Silo Catwalk by using Intermediate Jump Extends.
- Fixed: Central Reactor Core: It is now possible to logically reach Silo Catwalk as well with a Shinespark instead of only being limited to reaching Silo Entry.
- Fixed: Central Reactor Core: It is now expected to only Shinespark up to Silo Entry if you're able to reach the Save Station.
- Changed: Silo Catwalk: Going from Central Reactor Core to Silo Scaffolding with Hi-Jump is now Beginner Combat.
- Fixed: Restricted Back Door: Doing the Screw Attack Equipment Manipulation now requires Hi-Jump.
- Added: Restricted Back Door: A way to go up by using Hi-Jump, a Beginner Walljump and Beginner Movement.

##### Sector 1 (SRX)

- Changed: Lava Lake: Updated damage run logic and videos.
- Fixed: Lava Lake Annex: Scenarios where doing the damage runs with Varia Suit would expect only 40% of the necessary HP by making Damage Runs with Varia Suit Intermediate.
- Changed: Charge Core Arena: The requirements for fighting Charge Core-X have been lowered to require 60 damage on trickless, and hitless on Beginner Combat.
- Changed: Atmospheric Stabilizer Northwest: Shinesparking the Stabilizer from Yameba Corridor can now be expected in Door Lock Rando.
- Fixed: Atmospheric Stabilizer Northeast: Shinesparking the Stabilizer only being expected if the Primary Geron Weakness setting was disabled.
- Fixed: Charge Core Lower Access: Breaking the Bomb Blocks with Speed Booster expecting you to need Level-0 Keycard in Door Lock Rando.
- Fixed: Charge Core Arena: The Shinespark to get the item from Hornoad Housing expecting you to need Level-0 Keycard in Door Lock Rando.

##### Sector 2 (TRO)

- Changed: Zazabi Arena: The requirements for fighting Zazabi have been lowered. Fighting it with only Missiles can now be expected on trickless, with Beginner you now need 15 Missiles, and Health requirements have been lowered to 100 and 55 for trickless and Beginner Combat respectively.

#### Sector 3 (PYR)

- Changed: B.O.X. Arena: The requirements for fighting B.O.X. have been adjusted. It is now expected on Beginner Combat to fight it with fewer Missiles, on Advanced Combat to not miss a Missile. Additionally, dodging B.O.X. without Screw Attack or a Jump Upgrade is now expected on Intermediate Combat, and less health is for all Combat levels.
- Changed: Main Boiler Control Room: The requirements for fighting Wide Core-X have been lowered. Doing it hitless is now beginner, and the required health for trickless has been lowered to 100.

##### Sector 4 (AQA)

- Changed: Aquarium Pirate Tank: Adjusted the requirements for fighting the Aqua Pirates to be less lenient.
- Changed: Serris Arena: The requirements for fighting Serris have been adjusted. It is now expected on trickless to fight it with only Missiles, and Intermediate Combat now expects you to take either less damage or none at all.

##### Sector 5 (ARC)

- Changed: Flooded Access: Adjusted the requirements for fighting the Aqua Pirate when going up to be less lenient.
- Changed: Flooded Access: When going up, both the damage boost through the Aqua Pirate and dodging it have been bumped down to Beginner Damage Boost and Beginner Combat respectively
- Changed: Flooded Access: When going down, the damage boost through the Aqua Pirate has been bumped down to Beginner Damage Boost.
- Changed: Zebesian Waters: Adjusted the requirements for fighting the Aqua Pirates to be less lenient.
- Changed: Flooded Airlock: Adjusted the requirements for fighting the Aqua Pirates in Zebesian Waters to be less lenient.
- Fixed: Flooded Airlock: When coming from Cargo Hold, getting the item doesn't expect anymore dealing with the Pirates in Zebesian Waters.

##### Sector 6 (NOC)

- Changed: Varia Core Arena: The requirements for fighting Varia Core have been adjusted. Screw Attack and specific Beam upgrades now expect you to need less health to fight the boss.
- Added: X-B.O.X. Garage: Wall Jump (Intermediate) method to get from the bottom door to the top door.

### Metroid Prime

- Changed: The description for Legacy Mode to be clearer.

#### Logic Database

##### Phendrana Drifts
- Changed: Cleaned up the connections from Ruins Entryway to Courtyard Entryway:
  - Added: Several videos and comments for the tricks involved.
  - Added: Getting from the top of the ruined building to the stone archway is now possible with an Intermediate Damage Boost.
  - Added: Several alternative methods on getting on top of the fallen down stalactite.
  - Added: Getting from the stone archway to the middle-left rooftop via Beginner Momvement.
  - Added: Dashing from the middle-left rooftop to Courtyard Entryway is now possible with an Intermediate Combat/Scan Dash by dashing off of either the Sheegoth or the items drops from a crate.
  - Changed: Climbing the ruined building now requires Beginner Standable Terrain for the Beginner Bomb Jump. Doing it with only Bomb Jumps is now Intermediate.

### Metroid Prime 2: Echoes

- Fixed: Enabling Door Lock Rando makes the Generator consider this instead of always assuming it's disabled.

### Metroid Prime Hunters

- Fixed: Subterranean: The platform sometimes being unusable after Cretaphid v4 is defeated.

### Metroid: Samus Returns

#### Logic Database

##### Area 5 Tower Lobby

- Removed: Meboid Millpond: The starting location, as exporting a game that started there always failed.

## [12.0.0] - 2026-11-01

- Added: Logic databases can now make Event and Pickup nodes grant extra items or events when collected, on top of their own event or pickup. The generator and resolver take them into account, and each node grants them only once. They can be edited in the Data Editor.
- Added: When used via a flatpak, Randovania now has a desktop context option to open the Auto Tracker directly.
- Changed: Slightly visually improved the footer of the cosmetic dialogs.
- Fixed: Exporting a preset now works again.
- Fixed: Rare cases where a permalink for a randomized game that had pickup priorities with "very low" didn't import properly.

### Another Metroid 2 Remake

- Fixed: The chance for finding rare special items being lower than intended.

### Metroid Dread

- Changed: Models of Wave Beam, Missile Launcher, Ice Missile, Storm Missile, Cross Bomb and Power Bomb.
- Fixed: The death counter was incorrectly positioned in version 1.0.0 without the DNA HUD.

#### Logic Database

##### Cataris

- Fixed: Teleport to Ghavoran: Missing requirement that Door Lock Rando has to be disabled to use Speed Booster to get up to the teleporter without Gravity Suit.

### Metroid Fusion

- Added: An option to have an R-Button press toggle between the secondary weapons and primary weapons instead of needing to hold it.
- Changed: The timer that determines how much time needs to pass in a cold environment for knockback to occur now resets if you're not affected by cold, such as when equipping Varia Suit or going through a Door Transition.
- Changed: Security Shaft West will now always have the red Zeela present.
- Changed: When using the "Unlock Save and Recharge Station Hatches" option, the hatches between Docking Bay Climb & Docking Bay Access, as well as the ones between Clogged Cavern & Cavern Save Access are now also unlocked.
- Changed: Adjusted padding in the Hints, Goal and Gameplay preset tabs.
- Fixed: The "Final Mission" song in Main Deck will no longer turn off when disabling Charge Beam or Missiles.
- Fixed: Central Reactor Core now has the Kihunters only present after Yakuza was killed instead of them being there by default. Defeating Nettori makes them still dissapear.
- Fixed: The chance for Bob's true colors, and gold-plated Power Bombs being lower than intended.
- Fixed: Mono audio can now be selected when Stereo audio is enabled as the default option.
- Changed: The following pickups will now be placed in bulk at the same step during generation when multiple pickups are necessary to progress:
  - Missile Tank
  - Power Bomb Tank
  - Energy Tank

#### Logic Database

##### Sector 6 (NOC)

- Changed: Geron's Crossing: The Shinespark trick to break the bottom left bomb block can now be expected in Door Lock Rando seeds.
- Changed: Geron's Crossing: The Shinespark trick to destroy the Super Missile Geron can now be expected in Door Lock Rando seeds.

### Metroid Prime

- Fixed: The chance for special Missile Expansions being lower than intended.

### Metroid Prime 2: Echoes

- Fixed: The chance for your run being validated and special Missile Expansions being lower than intended.

### Metroid Prime Hunters

- Fixed: Hint text being cut off if the text was too long.
- Fixed: Sic Transit: The Shield Key pickup being unobtainable after defeating Slench 2.
- Fixed: Council Chamber: The Artifact pickup can no longer be collected without the Shield Key if it becomes an Octolith.

## [11.1.1] - 2026-10-06

- Fixed: Check if Beatable should no longer error in multiworld games.

## [11.1.0] - 2026-10-01

- Added: Async race rooms can now be multiworld. A room can be created with any number of worlds, each with its own preset, and is then played by teams instead of individual players. Each team races the multiworld on their own, and the teams' times are compared. An async race played in teams can either give the whole team one shared timer, or time every member separately and add their times up. Either way the team's captain starts the race for the team.
- Added: An async race room now tells you your own finished time as soon as your run is complete, rather than only once the whole race is over. In a race played in teams this is the team's time, however that team is timed.
- Changed: Updated the Nintendont version that is used when uploading it directly to the Wii. It will now reconnect to the network once it has lost a connection.
- Changed: The Map Tracker components are now docks that can be moved around.
- Fixed: The audit log of an async race room can now only be read by the room's creator.

### Metroid Dread

- Fixed: Solo games no longer show a message about being disconnected from Randovania.

#### Logic Database

##### Cataris

- Fixed: Green EMMI Introduction: The Sensor Lock on Door to EMMI Zone West Exit Path had an unintended open requirement override.

### Metroid Fusion

- Fixed: Zazabi now has the same amount of minimum jumps as in the vanilla game.

#### Main Deck

- Changed: Station Entrance: The Shinespark through the Speedbooster blocks is now always possible in Door Lock Rando.
- Changed: Central Reactor Core: The Shinespark from Silo Checkpoint to Silo Tunnel is now always possible in Door Lock Rando.
- Changed: Central Reactor Core: Doing the Shinespark from Silo Checkpoint to Silo Tunnel without Hijump has been changed to a Ludicrous Shinespark.

### Metroid Prime

- Changed: All beam charge combos now additionally have a pickup hint feature of being "a missile system" and "a missile-related upgrade" for consistency with Echoes.
- Added: A notification will appear in-game if Randovania reconnects to the game if several locations were collected while disconnected, to the point where it achieved an invalid state.

### Metroid Prime 2: Echoes

- Added: A notification will appear in-game if Randovania reconnects to the game if several locations were collected while disconnected, to the point where it achieved an invalid state.

### Metroid Prime Hunters

- **MAJOR** - Added: It is now possible to shuffle Octoliths anywhere in the game instead of being forced to only be in the Biodefense Chambers.
- Fixed: The Alimbic Turrets in Celestial Archives - Data Shrine 03 will now always respawn on room reload to prevent a softlock if the door to Synergy Core was not unlocked prior to leaving.
- Fixed: The boss door in all Biodefense Chambers will now unlock automatically when collecting the Octolith pickup.
- Fixed: Sic Transit: The scan door will now unlock in the post-boss layers if the shuffled Shield Key is collected.
- Fixed: Alinos Perch: The force field no longer despawns after defeating Cretaphid v3.
- Fixed: It is no longer possible to skip activating triggers when collecting certain pickups.
- Fixed: Certain values for starting Missiles/UA Ammo being invalid. The max capacity for starting is now set to 100.

#### Logic Database

##### Alinos

- Added: Crash Site:
  - Collecting the pickup in the Artifact Shield with a Wall Clip and either Missiles (Expert) or Magmaul (Advanced).
  - Bypassing the force field with a Wall Clip (Expert) and either Missiles or Magmaul.
- Fixed: Piston Hall: The pickup in the Artifact Shield now properly requires the correct Shield Key.

##### Arcterra

- Added: Sic Transit: Escaping the inner room with a Wall Clip (Expert) and either Missiles or Magmaul.

##### Vesper Defense Outpost

- Added: Weapons Complex: Collecting the pickup in the lower Artifact Shield with a Wall Clip (Advanced) and either Missiles or Magmaul.

### Metroid: Samus Returns

- Fixed: Items were not received in Multiworld until after a location had been collected in the game.
- Fixed: Solo games no longer show a message about being disconnected from Randovania.

## [11.0.0] - 2026-09-01

- **Major** - Added: Metroid Prime Hunters has been added. Shuffle the items including Artifacts and Refills, portal destinations, Force Field weaknesses, and even Shield Keys.
- Added: The Map Tracker can now be opened directly from the Open menu, by selecting which preset to use.
- Changed: Automatic Item Tracker: The layout and the theme are now split and can be selected separately.
- Changed: Improved average location distribution of "inert" pickups such as Prime Artifacts and Echoes STKs.
- Changed: The Nintendont connector will not try to connect to the Homebrew Channel anymore for giving better feedback.
- Fixed: Certain interactions with the server will no longer permanently fails in certain cases.


### Metroid Dread

- Changed: The following pickups will now be placed in bulk at the same step during generation when multiple pickups are necessary to progress:
  - Missile Tank
  - Missile+ Tank
  - Energy Part
  - Energy Tank
  - Power Bomb Tank
  - Flash Shift Uprade
  - Speed Booster Upgrade
- Fixed: Some situations where the generator thinks pathing via certain doors is not possible with randomized doors.

### Metroid Fusion

- Added: Playing on the same seed will now always have consistent patterns for Gadoras, Zazabi and Yakuza, instead of it being RNG dependant.
- Changed: When enabling Door Lock Rando for the default presets, Open Hatches are now also shuffled by default.
- Changed: Rephrased the text that appears when the Operations Deck Navigation Terminal or Restricted Navigation Terminal hints 0 Metroids.

#### Logic Database

##### Main Deck
- Changed: Operations Deck: Shinesparking up to reach the Operations Room Door is now possible in Door Lock Rando.
- Added: Operations Ventilation: It is now possible to destroy the Missile Geron by running into it from Operations Deck.
- Changed: Operations Ventilation: Shinesparking the Missile Geron is now possible in Door Lock Rando.
- Changed: Quarantine Junction: The Speedboost through the blocks from Main Elevator Access is now possible in Door Lock Rando.
- Central Reactor: Adjusted the Shinespark from Silo Checkpoint to Silo Tunnel:
  - Doing it without Hi-Jump is now a ludicrous Shinespark instead of intermediate Movement.
  - The Beam requirements have been adjusted. Having Wave Beam does not change the difficulty of the shinespark, not having Wave Beam bumps it to a ludicrous Shinespark.
- Central Reactor: Shinesparking up from the Save Station is now always possible in Door Lock Rando.
- Quarantine Bay: Added a node to refill infinitely, as it's very quick to do with the Hornoad.

##### Sector 1 (SRX)
- Changed: Watering Hole: Getting the item is now possible in Door Lock Rando.
- Changed: Charge Core Arena: Getting the upper item locked by a Shinespark is now possible in Door Lock Rando.
- Changed: Atmospheric Stabilizer Central: Sparking the Stabilizer from Stabilizer Checkpoint is now possible in Door Lock Rando.
- Changed: Atmospheric Stabilizer Southeast: Sparking the Stabilizer from Tourian Trapdoor or Zebesian Zag is now possible in Door Lock Rando.
- Changed: Zebesian Zag: Sparking the room up from Atmospheric Stabilizer Southeast is now possible in Door Lock Rando.

##### Sector 4 (AQA)
- Added: Evir Enclosure: A video to go up by freezing the Evir and performing Underwater Walljumps.

##### Sector 6 (NOC)
- Changed: Spaceboost Alley: It is now possible to escape with an intermediate Walljump, instead of being able to Single-Wall Walljump.
- Changed: X-B.O.X Arena Access: Shinesparking out of Spaceboost Alley is now possible in Door Lock Rando.
- Changed: X-B.O.X. Arena Access: Shinesparking out of Forbidden Entrance to Spaceboost Alley is now possible in Door Lock Rando.
- Changed: X-B.O.X. Arena Access: Shinesparking out of X-B.O.X. Arena is now possible in Door Lock Rando.
- Changed: Nocturnal Shaft: Shinesparking out of Forbidden Entrance to Pillar Highway is now possible in Door Lock Rando.

### Metroid: Samus Returns

- Fixed: Some situations where the generator thinks pathing via certain doors is not possible with randomized doors.

### Metroid Prime

- Fixed: Less vulnerable to "Alloc Failed" and frame-perfect cutscene skip crashes.
- Fixed: In some minimal inventory starts, players could use Power Beam and Scan Visor out of logic and experience other unintuitive behavior.
- Fixed: Gravity Suit HD model looking more blue/purple than the low-poly counterpart when color customized.
- Fixed: Power Suit and Varia Suit color customization both affecting shared chest-piece texture.
- Fixed: Warp-to-start tutorial text not visible on non-English languages.
- Fixed: Transport to Magmoor Caverns North: Longer load time when approached from Sun Tower Access.
- Fixed: Research Lab Hydra: Battle music behaving differently than vanilla.
- Fixed: Ruined Shrine: Large beetle does not aggro player until cutscene duration elapses regardless the cutscene was skipped.
- Fixed: Life Grove: Boostless spinner manipulation trick not working if the pillar rise cutscene is skipped.
- Fixed: Sunchamber: In specific circumstances, tentacles retracted while Flaahgra was not fainted.
- Elite Research: Softlock prevention was inconsistent across game versions. Prevention no longer locks the player in the room until they collect the item.
- Added: Players can temporarily unequip Gravity Suit using in-game options.
- Added: Replaced vanilla's inventory-based completion percent calculation with an algorithm based on location count. Completion percent now always reflects the progress towards collection of all non-nothing pickups in the player's world.
- Added: The color of Samus' Gunship can now be customized.
- Added: Rainbow Ball cosmetic option.
- Changed: Organized cosmetic options into collapsible sections, suit customization now features preview images and Fusion Suit color preferences are now saved independently from non-Fusion.
- Changed: Morph Ball now always renders the "inner glow" color appropriate for the current highest suit instead of the vanilla behavior which renders the "wrong" color when Spider, Gravity or Phazon are collected out of the vanilla-intended order.
- Changed: It is now impossible for players to load save slots which belong to another rdvgame or multiworld slot.
- Changed: In-game hint option is now hidden.
- Changed: Save Station Mines A: Automatically unlock gate if "Unlock Save Station Doors" option is enabled or any time the player spawns into the room (starting room, one-way anywhere elevator).
- Changed: Hive Totem: Removed door lock present on NTSC 0-02+.
- Changed: Research Lab Aether: Unlock door when the Metroid dies in addition to the breakable wall.
- Changed: Sunchamber: Doors no longer instantly lock upon entering.

#### Logic Database

- Changed: Games which start without Combat, Thermal and X-Ray Visor now require one of the three to target enemies or combat dash. All fight logic adjusted to require one Combat trick level higher when enemies are not able to be targeted.
- Changed: The use of the arm cannon is no longer dependent on acquiring Combat, Thermal or X-Ray Visor.
- Removed: All "No Gravity Suit" and "Enabled Allow Dangerous Gravity Suit Logic" requirements. These are no longer necessary due to the player's ability to unequip Gravity Suit. A FAQ entry has been added to assist with player education.

##### Magmoor Caverns

- Fixed: Monitor Station: Heat run logic assumed Charge Beam and Missiles could be fired without the Arm Cannon.

##### Phazon Mines

- Changed: Save Station Mines A: Now a valid target for Starting Room and Shuffled Elevator destination. No longer requires Scan Visor when "Unlock Save Station Doors" option is enabled.
- Fixed: Mines Security Station: The event to unlock the doors can now be logically visited multiple times, making it possible for it to be considered a safe action.

### Metroid Prime 2: Echoes

- Fixed: Viewing the Debug Info tracker layout doesn't cause disconnects anymore.

#### Logic Database

##### Dark Torvus Bog

- Added: NSJ variant of the BSJ to go up through Sacrificial Chamber before Grapple Guardian, set as advanced.
- Added: The various tricks that require power bombs to go up through Sacrificial Chamber now have videos.

## [10.10.0] - 2026-08-02

- **Major** - Added: Multiworld worlds can now be abandoned; abandoning a world is irreversible. An abandoned world can be played automatically by your own Randovania instance like a bot, via a dedicated game connection: it collects one location that is in logic for it every few seconds, and keeps doing so as it receives more items from other players.
- Added: You can now disable game connections, preventing them from connecting without having to be removed entirely.
- Changed: Automatic Item Tracker: The selected theme for the default game is now always shown while the selected game connection is not connected.
- Changed: The "History" tab in the "Multiworld session" window now displays pickups where the provider and receiver are the same world, even in non-coop sessions.
- Fixed: Automatic Item Tracker: The text "Not currently connected to any games" is now always shown when the selected game connection is not connected and no default game is set.
- Fixed: In the Data Visualizer and Editor, when the game uses region images these images are no longer be stretched in certain situations.
- Fixed: In the Data Visualizer and Editor, when panning away from the selected area the region image is now displayed correctly.
- Fixed: In the Data Visualizer and Editor, when changing the zoom the pan is adjusted now relative to either the center or the mouse position.

### Resolver

- Fixed: Some games being wrongly considered impossible.

### Another Metroid 2 Remake

- Fixed: Generating a game with the new Teleporter Pipes in final areas disabled no longer causes an exception.

### Metroid Dread

- Changed: The icon for the Super Missile in the automatic item tracker has been made lighter in color so that it matches the other icons better.

#### Logic Database

##### Burenia

- Changed: Merged event nodes for breaking the floor in Gravity Suit Tower, decluttering the room and helping the generator see when it is safe to complete the sequence.
- Changed: Added connection back to the Early Gravity Blob in the Gravity Suit Tower to help the generator see when it is safe to complete the breakable floor sequence.
- Changed: The dangerous logic surrounding the water underneath Drogyga in terms of getting up the left ledge and across to the right ledge is now waived. Logically by construction, if the water is there then Drogyga has been defeated, which requires Grapple Beam, which is a solution to the connections that are changed.

##### Cataris

- Fixed: The door into the Central Unit is changed from Access Open to EMMI Door.

##### Dairon

- Fixed: The door into the Central Unit is changed from Access Open to EMMI Door.
- Fixed: Destroying the Hidden Blob in Freezer was available as a dangerous action with neither Gravity Suit or Highly Dangerous Logic.

##### Ferenia

- Changed: The Twin Robot fight is now logically active from the start of the game, unless Highly Dangerous Logic is active. That means passing through the arena now logically requires meeting the fight requirements also before obtaining the Storm Missiles.

### Metroid Fusion

- Fixed: Typo in the knowledge trick description.
- Fixed: Generation now takes takes into account when Open Hatches in Door Lock Rando are shuffled.
- Changed: Removed short sounds from the title and epilogue sequences from the music shuffle pool.

#### Logic Database

##### Sector 1 (SRX)

- Fixed: Atmospheric Stabilizer Southeast: Destroying the Stabilizer with Screw Attack is now only possible if the Primary Geron Vulnerabilities setting is disabled. It's also not possible anymore to destroy it with Hi-Jump.
- Added: Atmospheric Stabilizer Southeast: Destroying the Stabilizer is now possible with Power Bombs and Beginner Knowledge if the Primary Geron Vulnerabilities setting is disabled.

##### Sector 3 (PYR)

- Changed: Alcove: The Intermediate Shinespark trick from Deserted Runway to Alcove no longer requires L0 Keycard in Door Lock Rando settings.

### Metroid: Samus Returns

- Changed: The Buff Charge Beam Doors option now also affects Beam Burst.
- Changed: Solo Plasma Beam now deals more damage to Steel Orbs.
- Changed: Grapple Beam is now auto-selected when you aim at a Grapple Beam shield.
- Changed: Usages of Power Bombs and Beam Burst to open Charge Beam Doors with the Buff Charge Beam Doors option disabled have been changed to no longer require Knowledge (Beginner).
- Fixed: The area item collection percentage is now correct and counts all items and all Metroids.

## [10.9.0] - 2026-07-06

- Added: The Data Visualizer now displays more information about Hint nodes.
- Changed: Updated the Nintendont version that is used when uploading it directly to the Wii.
  Includes faster connection speeds and better crash resilience.
- Changed: Nintendont Connector: Better error messages when connecting to an invalid Nintendont.
- Changed: Nintendont Connector: Increase the timeout limit from 5s to 10s.

### Another Metroid 2 Remake

- Fixed: The stream-friendly auto tracker theme now properly displays text when using the light theme.

### Metroid Dread

- Changed: Usages of Power Bombs to open Charge Beam Doors and destroying Enkies with the Power Bomb Limitations disabled have been changed to no longer require Knowledge (Beginner).
- Removed: The option for disabling required mains for Power Bombs has been removed. Old presets will still work, but
  are unsupported.

#### Logic Database

##### Artaria

- Added: Single-wall Wall Jump traversal option to get to EMMI Zone Dome.
- Added: Speed booster conservation trick to get to the top of the EMMI Zone Hub without disabled door lock randomizer.
- Added: Added several videos for various connections in Artaria.
- Changed: The connection from EMMI Zone Exit North to EMMI Zone Exit Northwest using Speedbooster is now classified as a Beginner Speedbooster Conservation trick.

### Metroid Fusion

- Fixed: Missile and Power Bomb ammo is now correctly capped at 999 and 99 respectively. This also prevents a softlock when using a Recharge Station with more than 246 Power Bombs.
- Changed: In Sector 5 - Training Grounds, lowered the Speed Booster runway by one tile to make it easier to shinespark through the door.

#### Logic Database

##### Main Deck

- Changed: Dark Stairwell: Using the hidden connection to/from Central Nexus can now expect Mid-Air Morphs instead of Bombs/Hi-Jump.

##### Sector 1 (SRX)

- Added: Atmospheric Stabilizer Northwest: Shinespark chain starting from Moto Motorway, recharging in Atmospheric Stabilizer Northeast, using any combination of either Wide, Plasma, or Wave Beam to clear Hornoad Hole and run off ledge in time to spark into the left slope, to ultimately spark into the stabilizer geron. Intermediate Knowledge, Intermediate or Advanced Combat, and Ludicrous Shinespark. Potential softlock after the hard parts are done.
- Added: Yameba Corridor: As above, but chaining sparks one room further, and including Charge Beam option. This trick must account for Hornoad Hole's room state after all stabilizers are restored: dodging the aerial enemy requires moving further left, necessitating tighter movement in Twin Junctions West, but no risk of softlock. Intermediate Knowledge, Advanced Combat, and Ludicrous Shinespark.

##### Sector 3 (PYR)

- Fixed: Attic: Breaking the bottom right bomb block with Screw Attack now requires Beginner Knowledge.
- Changed: Attic: Breaking the bottom right bomb block with an Intermediate Shinespark from Deserted Runway is no longer excluded from Door Lock Rando.

##### Sector 6 (NOC)

- Changed: Zozoro Wine Cellar: Zozoros can be frozen on the ground to give you enough height to reach the ledge, reducing Stand On Frozen Enemies to Beginner. Video replaced.
- Added: Zozoro Wine Cellar: Ludicrous Wall Jump into back of a Zozoro to Ludicrous Damage Boost, then Ludicrous Jump Extend to reduce invincibility frames to d-boost off another zozoro, then use Morph Ball jump extends to turn more quickly and reach the ledge.

### Metroid Prime

- Changed: Slightly reworked the way the inventory is read for the sake of a slight speedup. No expected changes in fuctionality.
- Fixed: The stream-friendly auto tracker theme now properly displays text when using the light theme.

### Metroid Prime 2: Echoes

- Changed: Slightly reworked the way the inventory is read for the sake of a significant speedup. No expected changes in fuctionality.
- Fixed: The stream-friendly auto tracker theme now properly displays text when using the light theme.

### Metroid: Samus Returns

- Added: Cosmetic option to reveal the map at the start (default: on)
- Added: Cosmetic option to use Fusion suits (default: off)
- Added: Preset option to skip the opening storyboard cutscene (default: off)
- Fixed: Spazer and Plasma beam projectiles no longer shoot through blocks without Wave
- Fixed: Exporter error when Door Lock Randomizer used "Access Open" as a "Doors to Change" option.

## [10.8.2] - 2026-06-14

### Metroid Prime

- Fixed: Edge case of Randovania sending wrong items to the game when it cannot read the inventory.

### Metroid Prime 2: Echoes

- Fixed: Edge case of Randovania sending wrong items to the game when it cannot read the inventory.

## [10.8.1] - 2026-06-13

- Changed: The seed hash text in the Multiplayer window can now be interacted with.
- Changed: Nintendont: The time on how long Randovania waits for requests for the Wii before it disconnects has been made consistent and reduced to 5 seconds.
- Changed: When using the Nintendont game connection, it will now give better feedback when you're in the Homebrew Channel and haven't launched Nintendont yet.

### Metroid Prime

- Fixed: Exporting for NTSC 0-01 and Korean
- Fixed: When having Randovania connected to the game while booting up or rebooting, it will not throw warnings (Dolphin) or disconnect (Nintendont) from the game.
- Fixed: Converting Metroid Prime 2: Echoes models for multiworld, for certain pickups.
- Fixed: When connected to the game via Nintendont, don't disconnect when resetting the game.

### Metroid Prime 2: Echoes

- Fixed: When having Randovania connected to the game while on the title screen, it will not throw warnings (Dolphin) or repeatedly disconnect (Nintendont) from the game.
- Fixed: When connected to the game via Nintendont, don't disconnect when resetting the game.

## [10.8.0] - 2026-06-01

- Fixed: The Spoiler: Playthrough window no longer errors when the first step is hidden by your filters.
- Changed: When using the Nintendont game connection, it will now give better feedback when you're in the Homebrew Channel and haven't launched Nintendont yet.

### Generator

- Fixed: When using logical pickup placement set to Major pickups or All pickups, generated pickups would not be considered required. For example, Red Keys in Metroid Prime 2: Echoes.

### Resolver

- Fixed: An issue where damage reduction multipliers above 1.0 were being ignored.

### Metroid Dread

- Added: Unique Save Slots cosmetic option. Stores this randomizer's saves in a unique location based on the seed hash.

#### Logic Database

- Fixed: Door override requirements for Shutter Gates (Flash Shift Doors) mentioned in version 10.5.0 didn't work and had no effect.

##### Artaria

- Changed: Implementation detail that should make the generator understand when the Varia Suit Climb is logically safe.
- Added: Added videos for reaching Door to EMMI Zone First Entrance from above before destroying the blob.

##### Dairon

- Changed: When comming in to Teleport to Artaria from Transport to Cataris, climbing up to above the Wide Block has these changes:
  - Using Grapple Beam now requires Grapple Movement (Beginner)
  - Using Simple IBJ now requires Diagonal Bomb Jump (Beginner)
  - Added option to use just Speed Booster with Speed Booster Conservation (Intermediate)

##### Ferenia

- Changed: Added Movement (Beginner) requirement to reach Missile Tank Pickup in Space Jump Room using Space Jump and Normal Bomb.
- Changed: Added Speed Booster Conservation trick to reach Missile Tank Pickup in Space Jump Room using Speed Booster. Beginner with Power Bombs and Intermediate with Cross Bombs.

##### Ghavoran

- Changed: Some implementation details surrounding the Chozo-X to help the Resolver in some cases.
- Fixed: Logic bug that failed to account for how, after fighting the Central Unit,  one needs to finish the Ice EMMI fight before leaving the EMMI Zone.

### Metroid Fusion

- Added: Environmental Damage (Heat, Lava, Cold, Acid) rates can now be configured.

#### Logic Database

##### Main Deck

- Changed: Habitation Deck Entrance: Changed the NHJ WJ Freeze trick from Movement (Advanced) to Stand on Frozen Enemies (Expert). Also added in Stand On Frozen Enemies (Beginner) to the other WJ trick to account for diffusion timing.

### Metroid Prime

- Fixed: Metroid Prime Lair: Softlock when playing with Skippable/Competitive cutscenes on platforms with faster than disk read speed (Nintendont, Dolphin Emulate Disk Speed: false, etc.) and the Subchamber Five cutscene is skipped after the next room has finished loading.
- Fixed: When having Randovania connected to the game while on the title screen, it will not throw warnings (Dolphin) or repeatedly disconnect (Nintendont) from the game.
- Fixed: Observatory: Softlock if the upper 1st-pass pirates are killed before entering the room
- Fixed: Training Chamber: Softlock if the room unloaded after triggering fight but before killing both ghosts (e.g. wallcrawl)
- Fixed: GM8E30 (Korean) support
- Changed: Wavebuster no longer consumes ammo if cancelled due to "point blank range" rule
- Changed: Updated tournament scan to include 2025 winners

#### Logic Database

- Changed: Reduced logical cost to open Wavebuster door locks: 11->10

##### Phendrana Drifts

- Changed: Transport to Magmoor Caverns South: Reorganized the climb from the elevator up to Transport Access for readability and consistency.
    - Changed: The L-Jump portion of the NSJ climb was increased from Beginner to Advanced.
    - Added: A way to climb without Space Jump or Bombs using a Ledge Clip Jump (Movement Expert) and then a Slope + L-Jump (both Advanced).

### Metroid Prime 2: Echoes

- Changed: Dark, Light, and Beam Ammo Expansions are now considered dark-aligned, light-aligned and both, respectively.
- Removed: A setting that disabled all room names on the map when elevators are randomized. This setting is redundant, since elevator rooms are not revealed on the map at all when randomized.

#### Logic Database

##### Sanctuary Fortress

- Changed: Minor adjustment aimed at making Aerie safer for the generator, no changes to requirements in practice.
- Fixed: It was not logical to fight Dark Samus 2 when comming in to Aerie with a randomized elevator.

### Metroid: Samus Returns

- Fixed: When you changed the final boss setting to not being Ridley and the pickup Ridley drops after defeat was an item which was exclusively on Metroids, it would not have spawned.

#### Logic Database

##### Area 6 Poisonous Tunnel

- Fixed: Going back from the Pickup to the upper section now has the correct requirements.

## [10.7.0] - 2026-05-02

### Generator

- Changed: Adjusted the check for which resources are unlocked safely after an action, so it both doesn't collect some dangerous actions too early, but also calculates deeper what is is safe.

### Metroid Dread

- Changed: Increased likelihood that doors that are logically challenging to reach get locks when using Individual Doors mode to randomize Door Locks.
- Changed: Increased likelihood of the generator placing Energy Tanks or Energy Parts sooner.

### Metroid Fusion

- Added: Door Lock Randomizer is now available.
- Fixed: Low-Health alarm now plays correctly when using the alternative Health Display.
- Fixed: HUD no longer disappears after saving the animals (again).
- Removed: MARS patcher version no longer appears on title screen.

#### Logic Database

##### Sector 6 (NOC)

- Added: X-B.O.X. Garage: Knowledge (Advanced) + Movement (Beginner) method to grab the upper item using power bombs without killing the Owtch.

## [10.6.0] - 2026-04-01

- Fixed: The resolver now correctly handles damage requirements with item alternatives.

### Metroid Dread

#### Logic Database

##### Burenia

- Added: Underneath Drogyga: Cross the grapple blocks with a horizontal bomb jump (Expert Diagonal Bomb Jump)
- Added: Underneath Drogyga: Climb out of the water after drogyga using single-wall wall jump with a water bomb jump

### Metroid Fusion

- Fixed: The credits text for random starting items now appears correctly.

#### Logic Database

- Changed: Blue-X Damage has been separated from Cold Damage.
- Changed: Acid Damage has been separated from Normal Damage.

##### Sector 1 (SRX)

- Update Ripper Sauna to use Acid Damage.

##### Sector 6 (NOC)

- Fixed: Nocturnal Shaft: When going from top right to top left, damage boosting through the Blue-X now correctly expects at least 70 health.

### Metroid Prime

- Fixed: Metroid Prime Lair: Black screen softlock if Subchamber Five cutscene is skipped late
- Fixed: Burn Dome: Wasps remain active if Incinerator Drone death cutscene is skipped on first frame
- Fixed: [PAL] Frost Cave: Game stutter when loading Hunter Metroid layer

### Metroid Prime 2: Echoes

- Fixed: All custom randomizer text now properly appears in all languages, though always in English.


## [10.5.0] - 2026-03-02

- Changed: Removed game-specific text from the preset editor's header to make information more clear for all games in RDV.

### Metroid Dread

- Added: Current and total DNA count are now displayed in the "Samus" menu on the pause screen. A cosmetic option is also available to display it in the HUD, next to the Death Counter (if enabled).
- Changed: The appearance of the Death Counter was improved to use an icon instead of the "Deaths:" text.
- Added: The current improvements gained to Speed Booster and Flash Shift from the "Upgrade" items (if present) will be displayed in the "Samus" menu.
  - The current "number of chained Flash Shifts" is displayed when Flash Shift Upgrades are present in the item pool, and either Flash Shift or at least one Flash Shift Upgrade has been obtained.
  - The current "time-to-charge Speed Booster" is displayed when Speed Booster Upgrades are present in the item pool, and either Speed Booster or at least one Speed Booster Upgrade has been obtained.
- Added: Icons for individual Beam and Missile upgrades are displayed in the header of each respective category in the "Samus" menu, clearly indicating whether or not "earlier" items have been obtained even if a "later" item was obtained first.
  - For example, if the player has obtained Plasma Beam, an icon will be displayed on the Beams category for Wide Beam. The icon will be "dimmed" if the player has not yet obtained Wide Beam, and it will light up once Wide Beam is acquired.
  - Likewise, if the player has obtained Wave Beam, an icon with similar behavior is displayed for Plasma Beam.
  - Likewise, if the player has obtained Ice Missiles, an icon with similar behavior is displayed for Super Missiles.
- Added: An option is now available in the "Other" preset settings tab to skip item acquisition popups, replacing them with a short on-screen message instead (similar to receiving Multiworld items).
- Added: An option to enable Lua debug logging is available in the Cosmetic Options dialog when "Show Experimental Settings" is enabled (intended for game patcher developers).

#### Logic Database

##### Burenia

- Added: Door Lock Overrides:
    - The Shutter Gate in Main Hub Tower Top leading to Flash Shift Room is now additionally logical with Speed Booster.
    - The Shutter Gate in Flash Shift Room is now additionally logical with Flash Shift Skip (Beginner) and either Wall Jump (Beginner) or using Spin Boost.
    - The Shutter Gate in Main Hub Tower Top leading to Underwater Horseshoe is now additionally logical with Speed Booster and either Speed Booster Conservation (Intermediate) or Speed Booster Conservation (Beginner) and Gravity Suit.

##### Cataris

- Added: Door Lock Overrides:
    - The Shutter Gate in EMMI Zone Exits West is now additionally logical with with many more options.
    - The Shutter Gate in Green EMMI Introduction is now additionally logical with with many more options.

##### Ferenia

- Added: Door Lock Override:
    - The Shutter Gate in Total Recharge Station is now additionally logical with Flash Shift Skip (Beginner) and either Movement (Beginner) or using Spin Boost.

##### Hanubia

- Fixed: Requirements for Power Bomb ammo in Ferenia Shortcut have been strengthened, so 2 ammo is required to reach the Pickup, 3 ammo is required to leave from the pickup, in either direction.
- Fixed: Requirements for Power Bomb ammo in Speedboost Puzzle Room have been strengthened, so 4 ammo is required to get from Ferenia Shortcut to the Navigation Station.

### Metroid Fusion

- Changed: The hatch graphics have been changed in order to be more accessible to color blind people.
- Changed: The Missile Geron in Sector 1 (SRX) - Yameba Corridor has been moved a few tiles to the left.
- Changed: Renamed a lot of rooms that either reference other Sectors or unofficial enemy names to be more aligned with where they are in the B.S.L rather than their destination. This is done in order to bring more clarity to them. The full list is as follows:
    - Main Deck:
        - Elevator to Sector 1 (SRX) => Sector Hub Lift 1
        - Elevator to Sector 2 (TRO) => Sector Hub Lift 2
        - Elevator to Sector 3 (PYR) => Sector Hub Lift 3
        - Elevator to Sector 4 (AQA) => Sector Hub Lift 4
        - Elevator to Sector 5 (ARC) => Sector Hub Lift 5
        - Elevator to Sector 6 (NOC) => Sector Hub Lift 6
        - Elevator to Sector Hub => Main Elevator
        - Elevator to Crew Quarters => Operations Deck Elevator
        - Elevator to Operations Deck => Crew Quarters Elevator
        - Elevator to Tourian (SRX) => Restricted Zone Elevator
        - Elevator to Habitation Deck => Nexus Elevator
        - Elevator to Central Nexus => Habitation Deck Elevator
        - Back Door to Sector 6 (NOC) => Restricted Back Door
    - Sector 1 (SRX):
        - Elevator to Main Deck => Sector 1 (SRX) Entrance Elevator
        - Elevator to Restricted Zone => Tourian Elevator
        - Glass Tube to Sector 2 (TRO) => Sector 1 (SRX) Eastbound Glass Tube
        - Glass Tube to Sector 3 (PYR) => Sector 1 (SRX) Westbound Glass Tube
        - Ridley Arena => Neo-Ridley Arena
        - Ridley Arena Access => Neo-Ridley Arena Access
    - Sector 2 (TRO):
        - Elevator to Main Deck => Sector 2 (TRO) Entrance Elevator
        - Glass Tube to Sector 1 (SRX) => Sector 2 (TRO) Westbound Glass Tube
        - Glass Tube to Sector 4 (AQA) => Sector 2 (TRO) Eastbound Glass Tube
        - Zoro Zig-Zag => Zig-Zag-Zone
    - Sector 3 (PYR):
        - Elevator to Main Deck => Sector 3 (PYR) Entrance Elevator
        - Glass Tube to Sector 5 (ARC) => Sector 3 (PYR) Westbound Glass Tube
        - Glass Tube to Sector 1 (SRX) => Sector 3 (PYR) Eastbound Glass Tube
    - Sector 4 (AQA):
        - Elevator to Main Deck => Sector 4 (AQA) Entrance Elevator
        - Cargo Hold to Sector 5 (ARC) => Cargo Hold
        - Glass Tube to Sector 6 (NOC) => Sector 4 (AQA) Eastbound Glass Tube
        - Glass Tube to Sector 2 (TRO) => Sector 4 (AQA) Westbound Glass Tube
    - Sector 5 (ARC):
        - Elevator to Main Deck => Sector 5 (ARC) Entrance Elevator
        - Flooded Airlock to Sector 4 (AQA) => Flooded Airlock
        - Glass Tube to Sector 6 (NOC) => Sector 5 (ARC) Westbound Glass Tube
        - Glass Tube to Sector 3 (PYR) => Sector 5 (ARC) Eastbound Glass Tube
    - Sector 6 (NOC):
        - Elevator to Main Deck => Sector 6 (NOC) Entrance Elevator
        - Glass Tube to Sector 4 (AQA) => Sector 6 (NOC) Westbound Glass Tube
        - Glass Tube to Sector 5 (ARC) => Sector 6 (NOC) Eastbound Glass Tube
        - Checkpoint to Restricted Zone => Authorization Checkpoint
- Fixed: The HUD no longer occasionally disappears after rescuing the animals.
- Fixed: Discrepancies on the map and minimap regarding boss icons.
- Fixed: Fixed a typo in the Open Sector Hub preset.

#### Logic Database

##### Sector 6 (NOC)

- Changed: Nocturnal Shaft: When going from top left to top right, dealing with the Blue-X is now trivial.

### Metroid Prime 2: Echoes

- Added: Added a notice to the door lock rando tab that new patcher is both required and will be enabled alongside any randomization settings.

#### Logic Database

- Changed: Fighting Bomb Guardian with only Charged Dark shots now requires 31 Dark Ammo and Combat Intermediate.

##### Sanctuary Fortress

- Added: Hall Of Combat Mastery: A ludicrous BSJ + Instant Morph over the spider track to access Central Area Transport East without Spider Ball or Space Jump Boots.

### Metroid: Samus Returns

- Fixed: Certain output preferences from old versions of Randovania no longer causes issues on start.

## [10.4.0] - 2026-02-01

- **Major** - Changed: The generator and resolver are now significantly faster.
  - For standard settings across all games, the mean time went from 5.38 seconds to 0.86 seconds - an improvement of 524%.
  - For Echoes door lock rando, the mean time went from 430 seconds to 15 seconds - an improvement of 2772%. Other games are similarly improved.
  - For a 100 worlds test multiworld, the mean time went from 2000+ seconds to 269 seconds.

- Added: Integration with LiveSplit One for Async Races - after some configuration, starting, pausing and finishing in LiveSplit One will update your status in the Async Race.
- Changed: The "Verify if game is beatable after ..." option is no longer experimental.
- Changed: The "Spoiler: Playthrough" tab was adjusted slightly to improve readability.
- Changed: When hiding item models or scans, the preset summary no longer references an ETM.
- Fixed: The "Spoiler: Playthrough" tab is much faster when calculating the playthrough, especially at high verbosity.
- Fixed: Reduced the Windows install size by about 7 MB, as a regression from last release.
- Fixed: Logical Pickup placement "All pickups" and expansions with negative amount are now compatible.
- Fixed: Impossible generation cases that are caused due to walking into a point of no return that's impossible to escape from.
- Fixed: Text such as the Seed Hash in the Async Race window is now selectable via mouse.
- Fixed: Saving previous versions of presets when modififying no longer fails on certain cases.
- Fixed: Certain scenarios at the start of generation with low possible actions are now less likely to fail.
- Removed: The "Consider possible unsafe resources" experimental option has been removed and is now always enabled. The speed up mentioned above are including the slowdown from this setting.
- Removed: The "Revised door solver" experimental option has been removed and is now always enabled.
- Added: Added "Create New Preset" button to preset menu to improve UX.
- Added: Added the ability to pan maps in the data visualizer by dragging with left or center click.

### Another Metroid 2 Remake

- Changed: Prime 1's Refill Pickups will now use more appropriate models.

### Factorio

- Fixed: Exporting from Flatpak now works.

### Metroid Dread

- Changed: Energy Parts are now logical.

#### Logic Database

- Changed: The energy requirements for the Corpius, Kraid, Silver Chozo Robot, Gold Chozo Robot and Gold Chozo Robot have been reduced, so that when using medium damage strictness the available energy is enough to satisfy these fights.

##### Artaria

- Changed: Minor adjustment in Arbitrary Enky Room to increase seed variety.
- Changed: Minor adjustment related to the EMMI Zone Spinner, to increase seed variety.

##### Cataris

- Changed: Minor adjustment related to Kraid to increase seed variety.

##### Ferenia

- Fixed: Removed Diffusion Abuse trick to push Wide Beam Block in Purple EMMI Arena. This one is impossible because when you want to aim you automatically enable the Omega Cannon.

### Metroid Fusion

- Added: Option to change Geron vulnerabilities to their primary weaknesses.
- Added: Cosmetic option that allows using an alternative health display on the HUD.
- Changed: The doors between Cathedral and Cathedral Save Access have been changed from a Level-0 door to an open one.
- Changed: Maximum Energy has been limited to 9999.
- Changed: Optimized the "Reveal hidden blocks" cosmetic option to now be nearly identical in performance compared to without it.
- Changed: Hatches during a Navigation Room Conversation will now always show as locked.
- Changed: Samus is now controllable during the animals freeing sequence, removing an RNG consistency issue.
- Fixed: Energy values over 2099 now correctly render in-game and on the file select screen.
- Fixed: The SA-X monster form will no longer form out of bounds and get stuck.

#### Logic Database

- Fixed: Typo on "Boss Ridley Defeated" event.
- Fixed: Getting the Operations Deck Navigation Hint now requires the L1-Keycard.
- Fixed: Getting the Restricted Sector Navigation Hint now requires the L4-Keycard.

##### Main Deck

- Changed: Habitation Deck: It's now possible to move from the top right door to the top left entrance after the animals have been freed.

##### Sector 2 (TRO)

- Fixed: Oasis is now included in the "near an extendable pillar" featural hint category.

##### Sector 6

- Changed: Clogged Cavern: Going down via the Speed Booster Blocks doesn't require Charge Beam or Intermediate Shinesparking anymore.
- Changed: Nocturnal Shaft: Going from the bottom door to the topmost door is now trivial.
- Changed: Warehouse: Going from the bottom level to the top level is now trivial.

### Metroid Prime

- Changed: AM2R's Drop Pickups will now use more appropriate models.

#### Logic Database

##### Chozo Ruins

- Changed: Revised the requirements for fighting Chozo Ghosts and made them consistent. Fighting multiple of them without Charge Beam is now Intermediate Combat, fighting a single one is still Beginner Combat.
- Changed: Reflecting Pool: Jumping off of the Stone Toad has been changed from the Standable trick to the Jump Off Enemies trick.
- Fixed: Ruined Gallery: Requirements for dealing with the enemies in the room.
- Changed: Ruined Nursery: The boost into the tunnel from the standable pillar was changed from Intermediate Movement to Advanced Movement.
- Fixed: Ruined Nursery: Requirements for dealing with the enemies in the room.
- Added: Ruined Nursery: Requirements for avoiding the Trigger that activates the Main Plaza Wasps. This includes:
  - Intermediate Knowledge and either Space Jump or Beginner Bomb Jump or Beginner Standable Terrain to get from Eyon Tunnel door to the North Atrium door.
  - Intermediate Knowledge, Beginner Standable Terrain and Bombs to get the pickup.
- Fixed: Ruined Fountain: The NSJ Dash over to the pickup now requires a visor.
- Fixed: Ruined Fountain Access: Requirements for dealing with the enemies in the room.
- Added: Ruined Shrine: Path from the Tower of Light Access Door to the Ruined Shrine Access Door via a Beginner Bomb Jump and Spider Ball.
- Added: Ruined Shrine: Multiple ways to go from the Tower of Light Access Door to the top of the Half-Pipe near the pickup:
    - Space Jump and Intermediate Standable Terrain
    - No Space Jump, Expert Standable Terrain and an Intermediate L-Jump
- Added: Ruined Shrine: An Intermediate dash from the top of the Half-Pipe to the Tower of Light Access Door with Space Jump.
- Changed: Ruined Shrine: Scan Dashing from the Ruined Shrine Access Door over the fight trigger to the Pedestal now also requires Intermediate Knowledge.
- Changed: Ruined Shrine: The NSJ escape from the pit now requires an Intermediate Dash, Intermediate L-Jump and Advanced Standable Terrain.
- Added: Ruined Shrine: Health requirements for dealing with the Beetles
- Changed: Ruined Shrine: Defeating the Beetles with only Bombs has been bumped to Expert Combat.
- Changed: Ruined Shrine: Getting the Morph Pickup after triggering the beetle fight via escaping the pit and dashing over the wall to the item now requires an Intermediate L-Jump, Advanced Standable Terrain and either an Expert Combat Dash or an Advanced Scan Dash.
- Fixed: Ruined Shrine Access: Requirements for dealing with the enemies in the room.
- Fixed: Sunchamber Access: Requirements for dealing with the enemies in the room.
- Fixed: Sunchamber Lobby: Requirements for dealing with the enemies in the room.
- Changed: Sunchamber: Jumping onto the plant after defeating the Chozo Ghosts is now trivial.
- Changed: Sunchamber: Reworked the Flaaghra fight. Key points are:
    - Killing Flaaghra with only Missiles is now Combat Beginner
    - There is now a way to kill Flaaghra with only 4 Missiles, gated behind Combat Advanced
    - Adjusted health requirements
    - Destroying the Bomb slots from outside is now Knowledge Intermediate
    - Destroying the Bomb Slots with Power Bombs is now Knowledge Beginner
    - Added a way to kill Flaaghra with Wavebuster, 20 Missiles and Ludicrous Combat
    - When fighting Flaaghra from the back, there is now an Intermediate Knowledge trick for using only 2 Power Bombs
    - When fighting Flaaghra from the back, you can now get to the platform via either an Intermediate Scan Dash, or a Beginner Scan Dash with Space Jump
- Fixed: Sun Tower: Being able to go down Sun Tower without having killed Flaaghra.
- Added: Watery Hall: Going to the Missile Expansion via an Intermediate Wall Boost without Gravity Suit.
- Changed: Watery Hall: Going to the Missile Expansion by going through Poison Water has had several changes: it is now gated behind Beginner Movement, it has slightly more accurate damage numbers now and it increases the difficulty of the tricks.
- Fixed: Watery Hall: Going to the Missile Expansion via a Bomb Jump is now possible without taking damage after Flaaghra has been defeated.
- Fixed: Watery Hall: Requirements for dealing with the enemies in the room.
- Fixed: Totem Access: Requirements for dealing with the enemies in the room.
- Fixed: Tower of Light: Climbing up the tower via an Oculus dash now requires you to have a visor.
- Removed: Tower of Light: Redundant combination of Combat Dash, L-Jump and Standable Terrain to collect the Pickup.
- Removed: Tower of Light: Redundant combination of Combat Dash, Slope Jump and Standable Terrain to collect the Pickup.

##### Tallon Overworld

- Added: Alcove: Escaping the pit with a Beginner Wallboost.

##### Phazon Mines

- Fixed: Killing Elite Pirates on Hard Mode now requires Missiles instead of Power Beams.
- Changed: Killing Elite Pirates with Beginner Combat but now requires Charge Beam or Plasma Beam, but less health.

### Metroid Prime 2: Echoes

#### Logic Database

##### Temple Grounds

- Added: Sacred Bridge: Crossing the room in reverse without opening the gate with a ludicrous IUJ and advanced movement.

### Metroid: Samus Returns

#### Logic Database

##### Area 2 Dam Entryway

- Fixed: Lightning Armor & Transport to Dam Exterior East: You can now logically unlock the door from the Elevator space.

## [10.3.2] - 2025-11-05

- Changed: The Multiworld Session is more responsive in sessions with many worlds.
- Changed: In a Multiworld Session with many worlds, the server now responds faster when exporting a world.

### Metroid Prime

- Fixed: Artifact Temple teleporter not working when room is reloaded and the warp cutscene is skipped.

## [10.3.1] - 2025-11-01

- Added: The Multiworld Session will now display when a world has been beaten. This is supported for the following games:
  - Another Metroid 2 Remake
  - Metroid Dread
  - Metroid Prime
  - Metroid: Samus Returns
- Added: 1 more joke hint.
- Changed: Centered the text at the top of the Hints preset settings.
- Changed: Cleaned up how Specific Pickup Hints are shown in the preset settings.
- Changed: Places that describe a preset with Specific Pickup Hints have slightly better grammar in some cases.
- Changed: The "Item Pool" tab is now called "Pickup Pool".
- Changed: Random starting items is now Random starting pickups.
- Changed: Minor pickups will not show in the credits anymore if you randomly started with them.
- Fixed: Admins can now abort a Multiworld generation again.
- Fixed: You can now abort a Multiworld generation again should you have been disconnected during the generation process.
- Fixed: HTTPS errors due to invalid certificates in certain platforms.
- Fixed: Eliminated some bias when picking hint features.

### Another Metroid 2 Remake

- Changed: When using Door Lock Rando with the Types mode, both sides will now always have the same door type.
- Changed: Renamed the "a beam upgrade" pickup category to "a beam".

### Factorio

- Fixed: A typo on the "Changes" preset page.

### Metroid Dread

#### Logic Database

##### Artaria

- Added: Extra requirements to break the blobs in Arbitrary Enky Room, to improve the quality of generated games.
- Fixed: Screw Attack Room: Using a Shinespark to reach Start Point 2 from the door to Transport to Burenia was missing a requirement on having activated the Rotatable.

### Metroid Fusion

- Added: 4 new hint location features: guarded by a Tank-Mimic, near a Geron, in a room with extreme temperatures, and activating a B.S.L. Systems Console.
- Added: 1 new pickup hint feature: Ice Related.
- Removed: "Multiple Pickups" as a hint feature.
- Fixed: "Security Shaft East" was missing from "Climbable Surface" feature hint.
- Fixed: Starting Pickups will now also show up in the credits spoiler.

#### Logic Database

##### Main Deck

- Added: Operations Deck: Reaching the top door via a Ludicrous Walljump and Ludicrous Jump Extend via Morphing.

##### Sector 2 (TRO)

- Added: Cathedral: Reaching the top part of the room from the bottom via Ludicrous Walljump and Ludicrous Jump Extend via Morphing.
- Added: Overgrown Entrance: Reaching the Tunnel from the bottom with Hi-Jump, Ludicrous Jump Bomb Jump and Ludicrous Walljump.
- Added: Level 1 Security Room: A way to reach the top left door from the top right door with Screw Attack, Ludicrous Walljump and Ludicrous Jump Extend via Morphing.
- Added: Puyo Palace: From Cathedral to top floor, a Ludicrous chain of Walljump, bomb, pause buffer morph Jump Extend back, to Walljump into Jump Bomb Jump, repeated a couple times to ascend up the left side.
- Changed: Crumble City: Collecting the upper Pickup now requires either Morph Ball or Beginner Movement to avoid softlocking.

##### Sector 3 (PYR)

- Added: Alcove: Reaching the top right door from the bottom right tunnel by ball jumping out of tunnel edge with either Spring Ball or Bombs and Advanced Walljumps.
- Added: Alcove: From the bottom right of the room, reaching the top right door with Ludicrous Walljump and Ludicrous Jump Extend via Morphing.
- Fixed: Alcove: Going from the bottom right of the room to the center with regular Bombs, now requires either Intermediate Mid-Air Morph, Beginner Mid-Air Morph with a jump upgrade, Springball or Intermediate Stand On Frozen Enemy.
- Added: Namihe's Lair: Advanced Walljump and Damage Boost to escape the Pickup area by getting hit by the Namihe's projectile.
- Added: Namihe's Lair: Expert Shinespark from Checkpoint Crossing Entrance to the Pickup.

##### Sector 4 (AQA)

- Added: Reservoir East: A Method from the room center to reach the right door using Hi-Jump, Expert Damage Boost and Expert Walljump. This is done by damage boosting off of a reformed Scizer's projectile to then Expert Walljump up to the monkey bars. If you have regular bombs, an Advanced Mid-Air Morph to break the bomb blocks and Walljump back up are also needed.
- Added: Pump Control: An Expert Jump Bomb Jump and Walljump up into the Pickup exit tunnel.

##### Sector 5 (ARC)

- Changed: Nightmare Hub: Flooded Access to Ruined Break Room, raised Jump Bomb Jump from Intermediate to Advanced.
- Changed: Gerubus Gully: Raised the Jump Bomb Jump to the Pickup from Intermediate to Advanced. In addition, you now also need to kill the Gerubus or have Combat Beginner.
- Changed: Gerubus Gully: Getting the Pickup with Screw Attack now requires either Bombs or Ludicrous Movement. This is due to the fact that the game processes item acquisition on every other frame with it coming down to luck whether you collect the item on the correct frame to escape before the Bomb Block respawns.
- Added: Gerubus Gully: Getting the Pickup with a Shinespark now requires either Bombs or Ludicrous Movement. See the explanation above as to why.
- Added: Gerubus Gully: Getting the Pickup with Powerbombs now requires either Bombs, 2 Power Bomb or Ludicrous Movement. See the explanation above as to why.
- Changed: Gerubus Gully: Raised Shinespark to Pickup trick difficulty from Beginner to Intermediate.

### Metroid Prime

- Fixed: Crash when entering Metroid Prime Lair while in Scan Visor
- Fixed: Rare crash that can happen in any room
- Fixed: Sheegoth intro cutscene not repositioning the player at the end if cutscene was not skipped in Chapel of the Elders
- Fixed: Artifact Temple totem hitbox persisting after Meta Ridley death cutscene
- Fixed: Sun Tower Access boxes being reloaded after performing Early Wild (inconsistent with vanilla)
- Fixed: Incorrect Energy Core platform behavior if cutscene skipped on wrong frame
- Fixed: Chozo music stopping upon entering Training Chamber
- Fixed: Appearance of "Remove Bars in Great Tree Hall" patch
- Changed: Charge and Charge Combo projectiles reflected from DLR doors no longer hurt the player
- Changed: Adjusted timing of the jingle and text after acquiring the item at each of the 4 vanilla Power Bomb Expansion locations
- Changed: Adjusted fit of main menu text to accommodate larger seed hashes
- Changed: Adjusted fit of DLR Blast Shields over doors
- Changed: Research Core cutscene camera angle will now be consistent regardless of the height of the placed pickup
- Changed: The Elite Pirate in Dynamo Access will now appear on the first pass rather than only after Plasma Beam has been obtained. This makes the behaviour easier to understand and fixes cases where a game becomes logically impossible.

#### Logic Database

- Changed: Going through Open Passages doesn't require to shoot a beam anymore.

##### Chozo Ruins

- Fixed: Ruined Shrine: Removed unnecessary dangerous requirements.

##### Phazon Mines

- Changed: Fighting an Elite Pirate/Phazon Elite now has consistent requirements in Dynamo Access, Elite Control and Elite Research.
- Changed: Adjusted the Requirements to fight and Elite Pirate/Phazon Elite to be more accurate.
- Fixed: Metroid Quarantine A: Jumping to the Spider Track Bridge from the Door to Quarantine Access A now requires you to be able to shoot Ice Beam in order to freeze Metroids as opposed to just having it in your inventory.
- Fixed: Metroid Quarantine A: Now correctly checks for the barrier to be lowered when going from Quarantine Access A to Front of Spider Track (Bridge).
- Fixed: Metroid Quarantine A: Now correctly checks for the Enabled Backwards Lower Mines going from Front of Spider Track (Wall) to Quarantine Access A.

##### Phendrana Drifts

- Added: Chozo Ice Temple: Documentation for reaching the Chozo Statue NSJ.
- Fixed: Chozo Ice Temple: Removed unnecessary dangerous requirements.
- Fixed: Control Tower: Removed unnecessary dangerous requirements.

### Metroid Prime 2: Echoes

- Fixed: Expansions with negative value now properly remove items in-game.
- Changed: Keybearer hints now randomly refer to a pickup feature, rather than targeting the same feature every time.
- Changed: Some hint features are now only used for lore hints, not for keybearer hints.
- Added: Some additional pickup features, used only for keybearer hints.

#### Logic Database

##### Agon Wastes

- Fixed: Security Station B: Removed unnecessary dangerous requirements and simplified connections.

##### Dark Agon Wastes

- Fixed: Portal Site: Removed unnecessary dangerous requirements.

##### Temple Grounds

- Fixed: GFMC: Removed unnecessary dangerous requirements.

##### Torvus Bog

- Fixed: Torvus Temple: Removed unnecessary dangerous requirements.
- Fixed: Training Chamber: Removed unnecessary dangerous requirements.

##### Sanctuary Fortress

- Fixed: Sanctuary Entrance: Now accounts for being able to reload the room to use the cannon.

##### Sky Temple Grounds

- Fixed: Sky Temple Gateway: Removed unnecessary dangerous requirements.

### Metroid: Samus Returns

- Added: Support for .cci rom files to use the same file for exporting and playing via Azahar.
- Added: Featural hint support, where hints may refer to various Features of a pickup or of a location. Read the Hints section for more details.
- Changed: Renamed the "Movement" Pickup category to "Jump Upgade". This was only used if a game in a Multiworld was hinting a Samus Returns pickup.
- Changed: Dropped support for Citra and switched to Azahar.
- Fixed: Reserve Tanks won't be hinted anymore.
- Removed: The Missile Related, Morph Ball Related, Beam Related and Key pickup features. These were only used if a game in a Multiworld was hinting a Samus Returns pickup.

## [10.3.0]

- Skipped for technical reasons.

## [10.2.0] - 2025-10-02

- Added: A warning when trying to generate a Multiworld game if a preset requires all Pickups to be obtainable.
- Added: Command line arguments for gathering statistics about a collection of generated games. These commands are intended for advanced uses only.
- Changed: Gave the window for viewing a Multiworld Session some slight visual readjustment
- Changed: Slightly increased the font size used in the status bar.
- Changed: Increased how long text in the status bar can be before it wraps.
- Changed: Gave the "Stop" button in the status bar an icon.


### Metroid Dread

- Added: The preset summary now lists when Flash Shift can be used without Main Flash Shift when having Flash Shift Upgrades.
- Added: The preset summary now lists when Power Bombs can be used without the Main Power Bomb when having Power Bomb Tanks.
- Changed: The preset summary lists when Power Bomb limitations is disabled instead of when it's enabled.
- Fixed: 2 Typos in the transporters preset page.

#### Logic Database

- Changed: Reworked Central Unit combat logic to reflect the increasing difficulty of later areas.

##### Elun

- Changed: Minor adjustment aimed at releasing the X parasites safer for the generator, no changes to requirements in practice.

### Metroid Fusion

- Added: Option that allows quick-morphing via the SELECT button.
- Added: 5 more joke hints.
- Added: A reference on where to play the randomizer in the credits.
- Changed: Infant Metroid hints have been reformatted for easier readability.
- Changed: Fixed formatting of locations in the credits that were incorrectly displayed if too long
- Changed: "guarded by a boss" feature hint has been reworked to "on a Core-x Parasite" for more clarity.
- Changed: Adjusted Credits to have the patching, Randovania and original team separated more clearly.
- Changed: B.O.X has been moved slightly to the left to avoid bumping immediately into him in a future setting.
- Changed: Main Deck Central Reactor Core: Moved the Door leading to Silo Tunnel back by a tile to prevent getting stuck in a future setting.
- Changed: Sector 1 Charge Core Upper Access: Moved the Door leading to Crab Rave back by a tile to prevent getting stuck in a future setting.
- Changed: Sector 1 Tourian Eastern Hub: Removed the shot blocks and remodelled the space leading to Animorphs to prevent getting stuck in a future setting.
- Changed: Sector 1 Twin Junctions Save Room: Moved the Door leading to Walljump Tutorial back by a tile to prevent getting stuck in a future setting.
- Changed: Sector 3 Security Access: Moved the Door leading to the Security Room back by a tile to prevent getting stuck in a future setting.
- Changed: Sector 4 Pump Control Save Room: Moved the Door leading to Breeding Tank Acecss back by a tile to prevent getting stuck in a future setting.
- Changed: Flooded Tower: Moved the Door leading to Mini-Fridge back by a tile to prevent getting stuck in a future setting.
- Changed: Geron's Crossing: Moved the Doors leading to the bottom side of Entrance Lobby and Vault back by a tile to prevent getting stuck in a future setting.
- Changed: Warehouse: Moved the Door leading to Zozoro's Wine Cellar back by a tile to prevent getting stuck in a future setting.
- Fixed: Typo in a joke hint.

#### Logic Database

##### Main Deck:

- Added: Operations Deck: Ludicrous JBJ to reach Operations Room using only Morph and Bombs.

##### Sector 1 (SRX)

- Added: Ridley Arena: Ludicrous JBJ to escape, having no Space Jump.

##### Sector 2 (TRO)

- Changed: Zoro Zig-Zag: Ludicrous JBJ from bottom door to break bomb blocks reduced to Expert.
- Changed: Cultivation Station: Advanced JBJ to bomb top floor blocks from beneath reduced to Intermediate.
- Changed: Puyo Corridor: Expert JBJ from right to left reduced to Advanced.
- Changed: Cathedral: Ludicrous JBJ to escape from bottom to top section reduced to Expert, accompanying ttv clip replaced by YouTube link having better input display.
- Changed: Data Courtyard: Advanced JBJ to break left block from beneath reduced to Intermediate.
- Added: Zazabi Arena: Ludicrous JBJ to escape, having no jump upgrades (besides bombs).

##### Sector 3 (PYR)

- Changed: Namihe's Lair: Expert JBJs, to both get the item and escape, reduced to Advanced.
- Changed: Processing Access: Expert JBJ off sova to top door reduced to Advanced.
- Changed: Glass Tube to Sector 5: Expert JBJ to break block reduced to Intermediate, via easier method.

##### Sector 4 (AQA)

- Changed: Security Bypass: Expert JBJ to break top floor bomb blocks from beneath reduced to Advanced.
- Added: Security Bypass: Expert JBJ to race to the top floor before bomb blocks reform.

##### Sector 5 (ARC)

- Changed: Crow's Nest: Ludicrous JBJ to break 2 reforming bomb blocks and jump through reduced to Expert.

##### Sector 6 (NOC)

- Changed: Entrance Lobby: Expert JBJ to bomb floor from beneath reduced to Advanced.
- Changed: Zozoro Wine Cellar: Expert JBJ to item reduced to Advanced.
- Changed: Twin Caverns West: Expert JBJ to tunnel reduced to Advanced.

### Metroid Prime

- Changed: Improved chance of successfully generating a game when shuffling everything on One-Way Anywhere elevator randomization.
- Changed: Disallowed shuffling the Essence Dead cutscene elevator on One-Way with Cycles and with Replacement, unless Skip Final Bosses is enabled, as otherwise that would leave no path to the Credits.

#### Logic Database

##### Chozo Ruins

- Changed: Hall of the Elders: The Bomb Jump to skip Spider Ball and Space Jump is now Expert instead of Ludicrous.
- Changed: Save Station 3: The Wall Boost to skip Morph Ball Bombs is now Expert instead of Ludicrous.
- Changed: Sunchamber: Fighting Flaahgra using Wavebuster instead of Morph Ball Bombs is now Combat Intermediate instead of Advanced.

##### Phendrana Drifts

- Removed: Frozen Pike: Logic for scaling the room from Pike Access to Transport Access without Morph Ball has been removed.
- Changed: Phendrana Canyon: The Combat Dash to obtain the item without Space Jump, Scan Visor, and Boost Ball no longer requires Damage Boosting and the Combat/Scan Dash has been changed from Advanced to Expert.
- Changed: Qurantine Cave: The Grapple Beam escape from the bottom of the room without Space Jump is now intermediate instead of advanced. With Space Jump it is now beginner instead of trickless.

##### Tallon Overworld

- Changed: Life Grove Tunnel: The Complex Bomb Jump to escape the half-pipe without Boost Ball is now Expert instead of Ludicrous.

## [10.1.0] - 2025-09-02

- Added: 7 Joke hints.
- Fixed: Hidden Pickups are not shown anymore in the "Pickup Hint Features" tab of a game.
- Fixed: A crash in Flatpak, should the default language not be set up correctly.

### AM2R

- Added: 2 Joke hints.
- Fixed: Joke hints are now always surrounded by asterisks.
- Changed: Renamed the "Misc" pickup category to "Bonus Upgrade".
- Changed: Health Drops, Speed Booster Upgrades, Flashlight and Blindfolds are not hinted as an Expansion anymore.
- Removed: Removed the "Key", "Energy Tank", "Morph Ball Related", "Beam Related" and "Missile Related" pickup categories from being hinted.

### Metroid Dread

- Changed: In Multiworld, don't send items to the game while it's not in-game.

#### Logic Database

##### Artaria

- Fixed: It is now logical to get back to the lower door in Grapple Beam Room without Grapple Beam, making it logical to escape without Grapple Beam when doors are randomized.

##### Burenia

- Added: A video for breaking the uppermost blob in Burenia Hub to Dairon with a pseudo-wave.

##### Cataris

- Fixed: An oversight where one would be expected to Ledge Warp out of the Diffusion Beam Room after collecting the Diffusion Beam, but in order to do so, one would need any bombs. And that bomb would be in that room.

##### Ghavoran

- Changed: Flipper Room: The Morph Ball Launcher now connects to the door to Navigation Station and is trivial, instead ot connecting to the door to Elun Transport Access and requiring that the Flipper has been rotated.
- Changed: Flipper Room: Spinning the Flipper with the ledge warp from below now connects from the door to Elun Transport Access instead of from the Tunnel to Spider Magnet Elevator. It is now also logical to perform the ledge warp from below when Transport Randomizer is disabled.

##### Ferenia

- Added: More ways to reach Space Jump Room Access from Underwater Bottom in Space Jump Room.

### Metroid: Samus Returns

- Changed: In Multiworld, don't send items to the game while it's not in-game.

### Metroid Fusion

- Added: The title screen will now display the Randovania and patcher version, as well as the Seed Hash.
- Added: 5 joke hints.
- Added: Racetime integration with category https://racetime.gg/mfr-rdv
- Fixed: Incorrect exporting behaviour, if the option to hide text of pickups was enabled.
- Fixed: Unable to export a randomized game, in case the input file could not be read.
- Removed: The "Anti-Softlock" option and instead made the following permanent changes:
  - Sector 2 Ripper Tower: The Crumble Block is moved one tile up to make it easier to Screw Attack the Bomb Block.
  - Sector 2 Crumble City: On the far left of the tunnel, the Shot Block has been changed into a Crumble Block.
  - Sector 2 Cultivation Station: The Bomb Block leading into the space with the Zoros has been changed into a Shot Block.
  - Sector 4 Reservoir East: The initial Bomb Block and the Shot Blocks leading up to the lower Pickup now never respawn.
  - Sector 4 Security Bypass: Collision in the dead-end puzzles has been changed to allow not softlocking when exploring without Bombs or Power Bombs.
  - Sector 6 Zozoro Wine Cellar: The Bomb Block that guards the item always respawns.

#### Logic Database

##### Main Deck:

- Changed: Yakuza Arena: Going up to the exit now requires either Yakuza to be killed or Beginner Knowledge.

##### Sector 1 (SRX)

- Fixed: Atmospheric Stabilizer Northeast - Fixed an edge case where a Shinespark trick from another room could be required even with obtaining Speedbooster in the same room
- Changed: Atmospheric Stabilizer Northeast - Changed the Shinespark trick from Advanced to Expert

##### Sector 2 (TRO)

- Changed: Ripper Tower: Due to removal of the "Anti-Softlock" option, breaking the block with Screw Attack now requires Beginner Knowledge instead of Intermediate.

##### Sector 4 (AQA)

- Changed: Reservoir East: Due to removal of the "Anti-Softlock" option, collecting the Pickup with only Power Bombs now always requires 2 Power Bombs.
- Fixed: Security Access - Fixed a trick video appearing incorrectly on the website.
- Added: Breeding Tank - Added an Advanced Movement trick with Space Jump to cross the tank
- Added: Breeding Tank - Added the Underwater Wall Jump trick videos

##### Sector 6 (NOC)

- Changed: Geron's Crossing: Going through the Super Missile Geron after defeating Varia Core-X now additionally requires Intermediate Knowledge.
- Changed: Clogged Cavern: Going through the Speed Booster Blocks after defeating Varia Core-X now additionally requires Intermediate Knowledge.

### Metroid Prime

#### Logic Database

##### Tallon Overworld

- Changed: Climbing Reactor Core with Bomb Jumps is now classified as Complex Bomb Jump(s) (Ludicrous).

##### Magmoor Caverns

- Changed: Twin Fires Tunnels - removed the L-Jump requirement for the Expert Bomb Jump towards Twin Fires.
- Fixed: Twin Fire Tunnels - corrected the damage required to escape the lava with Bombs only towards Tallon Transport West from 60 to 110.


### Metroid Prime 2: Echoes

- Added: 14 joke hints.

#### Logic Database

##### Dark Agon Wastes

- Changed: Minor adjustment aimed at making Amorbis safer for the generator, no changes to requirements in practice.

##### Sanctuary Fortress

- Changed: Minor adjustment aimed at making Aerie safer for the generator, no changes to requirements in practice.

## [10.0.1] - 2025-08-03

### Generator

- Fixed: Random transports in mode "One-way, anywhere", only supported in Metroid Prime and Metroid Prime 2 Echoes, being unable to generate.

## [10.0.0] - 2025-08-01

- **Major** - Added: Metroid Fusion has been added with full single player support. Includes random starting locations, some toggleable patches, and more.
- Added: 10 more joke hints.
- Changed: In the Multiworld Session window, renamed "Generate without spoiler" to "Generate for Race".
- Fixed: An error when the computer shuts down unexpectedly or crashes during a multiworld that corrupts some files and prevents Randovania from starting.

### Generator
- Added: The generator will now check for the count of major pickups when major/minor split is enabled.

### Metroid Dread

- Fixed: A crash when attempting to fire Proto EMMI's Omega Blaster while having 0 maximum missiles.

### Metroid: Samus Returns

- Added: 10 more joke hints.
- Fixed: Starting with extra Metroid DNA now counts toward the goal.
- Fixed: Exported games will now take up to 80% less storage space when music shuffle is enabled.
- Fixed: Shuffled music tracks now play at the correct volume in game.

## [9.3.1] - 2025-07-05

### AM2R

- Fixed: Exporting games now work.

## [9.3.0] - 2025-07-02

### Generator

- Fixed: Some cases where weights from certain actions would not be calculated correctly.
- Fixed: Pre placed pickups now avoid using locations configured as non-progression.

### Metroid Dread

#### Logic Database

##### Ghavoran

- Fixed: The door between EMMI Zone Exit Southeast and Blue EMMI Introduction is now considered as a Plasma Beam Door on both sides.

### Metroid Prime

- Added: Experimental option to pre-place Artifacts and/or Phazon Suit before generation.

### Metroid Prime 2: Echoes

- Added: "Captain" is now included as a possible word for the seed hash.

#### Logic Database

##### Agon Wastes

- Added: In Transport Center, added an Instant Morph + Bomb Space Jump (Advanced) method of climbing the half-pipe.

## [9.2.0] - 2025-06-02

- Added: 1 more Joke hint.
- Fixed: A rare division-by-zero error during generation when placing hints.
- Fixed: An error where turning off specific location hints would still consume that locations pickup as a viable hint target for regular hints.
- Fixed: The experimental option called Logical Pickup Placement is now respected by the resolver. It also now checks for items configured to be placed in their vanilla location.
- Added: The preset summary now displays a count of excluded locations, if there are any.

### Resolver

- Fixed: Bug that could lead to timeouts or longer resolving time in some cases.

### Metroid Dread

- Added: A 4 line non-progressive tracker layout.

#### Logic Database

- Changed: All instances of the Cross Bomb Skip trick that were previously rated as Beginner or Intermediate are now rated one level higher.
- Changed: All instances of the Single Wall Jump trick are now rated one level higher.

##### Artaria

- Changed: A small adjustment that should decrease the frequency of placing Morph Ball in the first accessible location in standard presets.

### Metroid Prime

- Added: Blast Shield Lock-On preset option.
- Added: Patch to fix Kerry Ann Odem's name in the credits on game version(s) where it is incorrectly spelled.
- Fixed: Main Plaza vault ledge door is now affected by door lock rando.
- Fixed: Elite Research Phazon Elite getting stuck on frame perfect cutscene skip.
- Fixed: Minor music transition fixes.
- Fixed: Chaos option export error when submerging rooms.
- Changed: [PAL] Remove extra door lock in Central Dynamo.
- Changed: [PAL] Load Hunter Metroid in Frost Cave.

### Metroid Prime 2: Echoes

- Changed: "Cheater's delight" pickups are now less likely to be hinted.

#### Logic Database

##### Sky Temple Grounds

- Added: Half pipe hint feature on War Ritual Grounds.

### Metroid: Samus Returns

- Changed: Display the number of remaining DNA in the DNA message before entering the final boss.
- Fixed: If Metroid Queen is the final boss and you don't have all DNA, the DNA message now appears.
- Fixed: For tanks with non required main option, the jingle of the tank item is played instead of the jingle of the main object.

## [9.1.1] - 2025-05-03

- Fixed: Duplicating a session now also duplicates the admin settings for Co-op and "Everyone can claim worlds".

### Cave Story

- Fixed: A regression introduced in 9.1.0 that made all received pickups in multiworld behave as Nothings.

## [9.1.0] - 2025-05-01

- Added: After clicking the "Login with Discord" button, a link and a QR Code are displayed instead of opening the default browser directly.
- Changed: The relative time to start/finish in Async Race rooms now update as time passes, and the window reacts appropriately when the race starts and finishes.
- Changed: The default and minimum size for the area view in the data visualizer has been increased.
- Fixed: A server issue that caused async race exporting of AM2R and MSR to let you easily view the spoiler.
- Fixed: When submitting proof for an async race, it is now clearer that it's only providing a proof URL is not required if submission notes were given.
- Fixed: Clicking links to the Data Visualizer should now open all links succesfully.
- Removed: The initial Randovania screen no longer contains the list of supported games.

### Generator

- Fixed: Bugs where the generator would collect dangerous resources too early, leading to generation failure in some cases.
- Fixed: Bug where the requirements that apply beyond a point of no return weren't considered correctly.
- Improved: Try a little harder to check if seemingly unsafe options are actually safe.

### AM2R

- Fixed: Long Beam, Infinite Bomb Propulsion and Walljump Boots now show up in the credits spoiler log.

### Cave Story

- Changed: Outer Wall is now a separate region.

### Factorio

- Fixed: Random recipes can no longer have multiples of Modular Armor, Power Armor and Power Armor Mk2 as ingredients, as the game doesn't allow these to stack even on the assembler input.

### Metroid Dread

- Changed: The maximum number of Speed Booster Upgrade items that will have an effect is now 4 instead of 5 (any further upgrades have no effect). This is to prevent a quirk with inconsistent Speed Booster activation with very short charge times.
- Fixed: The patching data being exported on race seeds.
- Fixed: Speed Booster Upgrade items will no longer be hinted or included in the credits.

#### Logic Database

##### Artaria

- Added: In EMMI Zone Hub, it's now logical to climb to the Dock to EMMI Zone Exit South by using Flash Shift.

### Metroid Prime

#### Logic Database

- Fixed: Fix the Door Lock Rando misc resource being called Dock Rando.

##### Phendrana Drifts

- Fixed: Observatory: Logic will now properly reflect the fact that you can activate the Observatory even after collecting the item in Research Core.

### Metroid Prime 2: Echoes

- Changed: The Light and Dark regions are now properly different regions for Randovania.
- Fixed: Booting the game using the included Nintendont should no longer hang with a black screen.

### Metroid: Samus Returns

- Fixed: The patching data being exported on race seeds.

## [9.0.0] - 2025-04-01

- **Major** - Added: Factorio has been added. Shuffle the tech tree, recipes for science packs. The native multiplayer is fully supported, while Multiworld isnt'.
- **Major** - Added: Featural Hints. Echoes and Cave Story now use a brand new hint system, where hints may refer to various Features of a pickup or of a location. Read the Hints section for more details.
- **Major** - Added: Co-op as an additional Multiworld Mode. In Co-op, multiple people can share Worlds together, which means that they will share their inventory. This works for all games that support Multiworld.
- **Major** - Changed: The trick level "Hypermode" has been renamed to "Ludicrous". This new name is game agnostic and more properly describes the difficulty of this category.
- Added: Async Races can now be hosted and joined directly from Randovania.
- Changed: Updated included Nintendont to a newer version that includes the latest changes from the official Nintendont. This also means that the Nintendont configuration was reset to what it is by default.
- Changed: The "Spoiler: Playthrough" tab is significantly easier to read and follow along with.
- Fixed: The "Spoiler: Playthrough" tab is much faster when calculating the playthrough.
- Fixed: Typo in dialog about generated game hash being different from expected.
- Fixed: The map tracker now correctly accounts for door locks that have been modified statically by settings such as unlocked Save Station doors.

### Door Lock Randomizer

- Added: Hint placement for seeds with individual door lock randomization now uses the resolver to help determine what to hint. This should result in significantly more useful hints in these seeds.
- Changed: When checking doors that are completely unreachable (such as uncrashed Frigate in most Metroid Prime presets), the resolver is no longer run. This should improve generation time slightly.
- Changed: The lists of weaknesses in the Door Locks preset settings tab are now sorted more naturally, and aligned with each other.
- Fixed: Bug in the revised door solver that would result in permanently locked doors being placed when they shouldn't.
- Fixed: Minor edge case where damage wasn't considered when placing permanently locked doors.

### Generator

- Added: Experimental option under Generation -> Logic Settings that improves the results of generation but increases generation time.
- Fixed: Generator action weights were being incorrectly calculated.
- Fixed: When calculating reach with unsafe resources, the generator no longer ignores some valid options.

### Hints

- **Major** - Changed: Hints are now placed after pickup placement, rather than during. This should result in more interesting hints in all games.
- Added: Games with hints now share a unified Hints tab in the preset editor window. New settings have been added to disable various kinds of hints.
- Added: Every game now has a "Pickup Hint Features" tab where you can view which Features apply to which pickups.
- Added: Cave Story and Echoes now have a "Pickup Location Features" tab where you can view which Features apply to which locations.
- Added: Location Features can be viewed in the Database Viewer.
- Added: 3 more generic joke hints.
- Added: The Hints Spoiler tab now indicates which location a hint is pointing to.
- Changed: The Hints Spoiler tab sorts its entries in a more helpful manner.
- Changed: Some joke hints are now shared between all games that use them.
- Changed: Hints now prioritize non-progression major items rather than progression minor items.
- Fixed: It is now properly impossible for multiple hints to point to the same location.

### Resolver

- Fixed: Some seeds being considered impossible when finding a progressive item in an area where a later item in the progressive chain is required to leave.
- Fixed: Minor edge case where a seed might be considered impossible due to missing consideration of damage.
- Fixed: Some seeds being considered impossible in cases where damage requirements are spread between multiple connections.
- Fixed: A recent regression in the resolver that made it significantly slower has been fixed.

### Metroid Dread

- Fixed: GUI formatting on the game page.
- Fixed: Starter Preset now has a proper description.

#### Logic Database

- Changed: The Silver Robot fight now have higher health requirements when doing the fights without Power Bomb or Screw Attack
  - This list replaces `Flash Shift or Combat (Beginner)` from the previous set of requirements
  - Without Combat tricks: Requires Flash Shift or Spin Boost, and 499HP
  - On Combat Beginner: Either Flash Shift or Spin Boost, and 399HP; Or 299HP
  - On Combat Intermediate: 199HP
  - Or simply Combat Advanced
- Changed: The Gold Robot fight have the same upgrade to the requirements as the Silver version, except all HP requirements are 100 higher.
- Changed: The Twin Robot fights have the same upgrade to the requirements as the Gold version, except all HP requirements are 100 higher again.

##### Artaria

- Added: Accessing the top pickup in Screw Attack Room with a Shinespark by going down through the water basin. Requires either Screw Attack or Morph Ball and Gravity Suit.
- Added: Logically flipping the Screw Attack Room Spinner and using Shinespark to immediately reach the left side platform. Requires Highly Dangerous Logic or Screw Attack.
- Added: Accessing Start Point 2 in Screw Attack Room using a Shinespark. Requires either Screw Attack or Morph Ball and Slide.
- Added: Damage Boost with Spin Boost to get Missile Tank 1 in Melee Tutorial Room, before X are released, using Highly Dangerous Logic.
- Changed: Flipping the spinner in Screw Attack Room when by going from the door to the transport is now logically possible also after having flipped the spinner, unless Highly Dangerous Logic is enabled.
- Changed: All other connections in Screw Attack Room that are only open before flipping the spinner are now only logical when Highly Dangerous Logic is enabled.
- Changed: The conditions that depends on not having blown up the blob in Screw Attack Room are now only logical when Highly Dangerous Logic is enabled.
- Changed: In White EMMI Arena: Reaching Door to EMMI Zone Spinner (Middle) from Door to Central Unit Access (Charge) with Spin Boost now requires Wall Jump (Beginner).
- Changed: In EMMI First Chase End: Reaching Door to Teleport to Dairon (Top) with Spin Boost now requires Wall Jump (Beginner).
- Changed: In Screw Attack Room: Reaching Next to Upper Tank from Total Recharge with Spin Boost no longer requires a Wall Jump trick.
- Changed: It is now logical to access the Chain Reaction Device after ending the Chain Reaction sequence. This also means climbing the Chain Reaction Room later has slightly fewer requirements.
- Changed: Using the Stand On Frozen Enemies trick to get Missile Tank 1 in Melee Tutorial Room now requires Highly Dangerous Logic.
- Changed: Fighting Corpius without tricks now requires 198 damage, down from 199. This makes the fight logical on Strict Damage strictness with 1 Energy Tank.
- Changed: The connection in Arbitrary Enky Room directly from Start Point to Dock to Teleport to Dairon is now always logical when having Morph Ball.
- Changed: The two Blobs in Arbitrary Enky Room now use the same event for logical purposes.
- Fixed: Using Speed Booster to Shinespark to the top pickup in Screw Attack Room now requires Door Lock Rando to be Disabled.

##### Burenia

- Added: In Main Hub Tower Bottom: Reach from Alcove Across Grapple Block to Ledge above Grapple Block using Spin Boost.
- Added: In Main Hub Tower Bottom: Reach from Water Space Jump Platform to Door to Save Station South Access (Lower) using Gravity Suit, Spin Boost and Movement (Beginner).
- Changed: In Main Hub Tower Bottom: Reaching Door to Save Station South Access (Lower) from Above Screw Attack Blocks with Spin Boost now requires Wall Jump (Beginner).
- Changed: In Main Hub Tower Bottom: Reaching Ledge above Grapple Block from Water Space Jump Platform using Spin Boost now requires either the Grapple Block Event or Wall Jump (Beginner).

##### Cataris

- Added: The pillar in Moving Magnet Walls (Small) can now be crossed with Spin Boost and Wall Jump (Intermediate).
- Changed: The Energy Part pickup in Thermal Device Room North no longer requires the Varia Suit if the "Cataris - Lower Lava Button" event has been triggered.
- Changed: The blob in Z-57 Heat Room West (Right) now requires the Varia Suit to be destroyed.
- Changed: Using Spin Boost in conjunction with the Slide Jump to reach the upper part of the Experiment-Z57 room now requires Wall Jump (Intermediate).
- Changed: Using Spin Boost to do the First Blob event in Z-57 Heat Room West (Left) now requires Movement (Beginner).

##### Dairon

- Changed: Reaching the tunnel at the top of Central Unit Access with Spin Boost now requires Movement (Beginner), but remains trickless with Space Jump.

##### Elun

- Changed: Using Cross Bombs to get past the Fan in Fan Room left to right has been increased from Movement Beginner to Intermediate, and a video has been added to the database.

##### Ferenia

- Changed: Using Cross Bombs to get past the Fan in Fan Room right to left has been increased from Movement Beginner to Intermediate, and a video has been added to the database.

##### Ghavoran

- Fixed: The connections to fight the Golden Robot no longer require the X to not be released when doing the fight normally. This doesn't change what is logical, but makes it easier for the generator and resolver to release the X.

### Metroid Prime

- Fixed: A very precise situation that could lead to pickups not being sent properly.

#### Logic Database

##### Phazon Mines

- Fixed: Metroid Quarantine A: Getting the Missile Expansion via using the Spider Ball Track now requires Morph Ball.
- Fixed: Ore Processing: Getting from Door to Elevator Access A to Door to Storage Depot B via Power Bombs, Space Jump and L-Jumps now requires Morph Ball.

### Metroid Prime 2: Echoes

- Removed: Relative hints will no longer be placed.
- Changed: Legacy multiworld sessions where an Echoes hint points to a Cave Story item may have very slightly altered wording.
- Changed: A legacy relative hint pointing to a Nothing will now always refer to it by name.
- Changed: Keybearer hints may refer to pickups using different categories than before.
- Fixed: Seeds with individual Door Lock Randomizer enabled should see more door variety in the lategame.
- Fixed: When using the new experimental generator setting to consider possible unsafe resources, the Starter Preset can once again see Missile Launcher placed in the GFMC Compound crate.
- Fixed: Translators will no longer be hinted by hints of their own color.
- Fixed: Cannon Ball and the multiplayer pickups can no longer be selected as starting pickups, since they did not work in-game when doing so.
- Fixed: A very precise situation that could lead to pickups not being sent properly.

#### Logic Database

##### Agon Wastes

- Changed: Mining Plaza: Climbing the room with Screw Attack and no Space Jump bumped up to intermediate movement.
- Changed: Trial Grounds: Climbing the room with Screw Attack and no Space Jump bumped up to intermediate movement.

##### Temple Grounds

- Changed: Temple Assembly Site: Reaching the pickup location with Screw Attack and no Space Jump lowered to beginner movement.

### Metroid: Samus Returns

- Fixed: One Area 8 theme from not being included in music shuffle.
- Removed: Enabling the automatic item tracker is no longer a cosmetic option, as it is now forced to always be enabled.

#### Logic Database

#### Area 4 Central Caves

- Fixed: Starting in Spazer Beam Chamber now places Samus in the correct room.

#### Area 4 Crystal Mines

- Fixed: Renamed the room "Gamma Arena" to "Gamma+ Arena".
- Fixed: The Gamma+ Metroid being classified as a Gamma Metroid, thus having the wrong requirements.

#### Area 5 Tower Exterior

- Fixed: Starting in Screw Attack Chamber or Zeta Arena Access now places Samus in the correct room.

##### Area 5 Tower Interior

- Fixed: Grapple Shuffler - Coming back up from the pickup if it was reached via a Melee Clip.

## [8.9.0] - 2025-02-02

- Added: It is now possible to focus the game images in the "Games" tab via a Keyboard.
- Added: Experimental option under Generation -> Logic Settings that makes an early check if the game is unbeatable due to options such as starting location, transports etc.
- Changed: Wording on the Door Locks preset tab to be clearer.
- Changed: The main Randovania window now doesn't have an unnecessary border.
- Changed: The highlighted button in the cosmetic options is now `Accept` instead of `Reset to Defaults`.
- Changed: Node details in the Data Visualizer now have word wrap.

### AM2R

#### Logic Database

##### Main Caves

- Added: Mining Facility Alpha Nest Access now has a Spider Ball method of crossing the room from either side.
- Added: Mining Facility Gamma Nest Access now has a Spider Ball method of crossing the room from either side.

### Metroid Dread

- Added: There is now a preset option for each region that will remove all of its light sources when enabled, making the game very dark.

#### Logic Database

- Fixed: A typo in the event name Artaria - Prepare Speedboost in Map Station has been changed from Prepare Speeboost in Map Station.
- Changed: Various locations listed below are altered in ways that improve the quality of generation and resolution. What is and isn't in logic should remain unchanged.

##### Artaria

- Added: In White EMMI Introduction: Climb from  Door to Teleport to Dairon (Lower) to Door to Teleport to Dairon (Thermal) by grapple-jumping on the falling magnet platform.
- Added: It is now logical to blow up the Proto EMMI blob in Melee tutorial from the right, with Wave Beam, Diffusion beam or a Pseudo Wave Beam (Intermediate) using Morph Ball, Wide Beam and Charge Beam.
- Changed: The logic surrounding the Single Use Slide in EMMI Zone Dome now makes it so that the event nodes remain logically accessible after collecting the event.
- Changed: It is now logical to go back to the event node for blowing up the Proto EMMI Blob from the right.

##### Cataris

- Changed: It is now considered logical to go back into Kraid's area using the normal entrance after defeating Kraid, if all the blobs necessary to go around have been blown up.

##### Dairon

- Changed: The logic in the Freezer is changed so that traversing the right part of the room ignores the dangerousness of turning on the Freezer generator. Meanwhile, all connections in the left part of the room that can be used before turning on the generator now require Highly Dangerous Logic.

##### Ghavoran

- Changed: It is now logical to go back to the event node for flipping the Super Missile Rotatable from the tunnel under it.
- Changed: It is now logical to go back to the event node for lowering the Super Missile Spider Magnet from the tunnel under it.

### Metroid Prime 2: Echoes

- Changed: Double Damage is now classified as a Beam instead of a Suit.
- Fixed: Typo in the Differences tab.
- Added: FAQ entry for light beam transport requirements.

#### Logic Database

##### Agon Wastes

- Added: Mining Station B: Hypermode method to open the portal without Space Jump Boots or Morph Ball Bombs.

##### Torvus Bog

- Added: Torvus Grove: Two expert difficulty methods to cross the upper part of this room without Space Jump Boots.
- Added: Torvus Plaza: Using Boost Ball and standables to reach the pickup without Spider or Screw Attack.

##### Sanctuary Fortress

- Added: Worker's Path: Advanced bomb jumps to get to the cannon platforms NSJ.
- Added: Grand Abyss: Expert extended dashes and standables to cross from the Vault side to the Watch Station side.

##### Ing Hive

- Added: Hive Dynamo Works: Advanced/Expert NSJ Extended Dashes to go across the gap with the grapple point.
- Added: Hive Entrance: Expert inbounds method to get to the item without Light Suit.
- Changed: Temple Security Access: Crossing the room after the gates have been triggered with only Screw Attack no longer requires Screw Attack at Z-Axis.

### Metroid: Samus Returns

- **Major** - Added: Split beams and suits. When playing with non-progressive beams or suits, each individual upgrade provides a unique effect instead of providing the effects of all previous upgrades. For suits, protection against lava requires having both suits, whereas Gravity on its own just provides reduced damage and free movement.
- Changed: The hinted item after collecting the last required DNA is now dependent on the final boss. The Baby Metroid is hinted for Proteus Ridley, the Ice Beam for Metroid Queen and the Bomb for Diggernaut.
- Fixed: Prevented the block with a hidden item in Area 4 Central Caves - Transit Tunnel from being destroyed from another area, causing the item disappear.
- Fixed: Incorrect rotation of a progressive item if the previous stage of the progressive item was received without leaving the area.
- Fixed: Once you have collected all Metroid DNA, when traveling from Surface West to Surface East, a message will always appear asking if you want to fight Proteus Ridley or not. Canceling the message will load Surface East like normal. This is to prevent Surface East from being potentially inaccessible if the only entry point is from Surface West.
- Fixed: Issue where reloading an area would retain the disconnected status regardless if the disconnect message was displayed or not.

#### Logic Database

##### Area 4 Central Caverns

- Added: Transport to Area 3 and Crystal Mines: A beginner Spider Ball Clip to reach the elevator to Crystal Mines from the bottom Chozo Seal with Space Jump.

##### Area 5 Tower Exterior

- Added: Tower Exterior Spider Ball Clip added to traverse from Next to Teleporter to Pickup (Super Missile Tank Bottom).

## [8.8.0] - 2025-01-02

- Added: Experimental preset option to place all majors or pickups logically. This makes sure pickups that are not required can be collected.
- Fixed: The map tracker no longer opens if the starting location prompt was cancelled.

### Metroid Prime

- Changed: The refill pickups don't show the irrelevant explanation about how much underlying ammo will be provided.

#### Logic Database

##### Tallon Overworld

- Fixed: Artifact Temple - Using the Artifact Temple Transport now expects Ridley to be defeated first.

### Metroid Prime 2: Echoes

- Fixed: Error when splitting or unsplitting Beam Ammo Expansions when there are a total 0 Beam Ammo expansions.

### Metroid: Samus Returns

#### Logic Database

##### Area 2 Dam Exterior

- Added: Spike Ravine - Collecting the pickup from below with High Jump Boots, Super Jump (Expert), and Unmorph Extend (Advanced).

##### Area 5 Tower Exterior

- Fixed: Starting in Screw Attack Chamber now places Samus in the correct room.

## [8.7.1] - 2024-12-05

### Cave Story

- Fixed: Curly's item in Plantation is now always sent in multiworld
- Changed: Loading a save in Jail no. 1 will now remove the block if the chest has been opened
- Changed: The helper block in Grasstown to return from east to west has been lowered by one block to make the jump easier
- Fixed: The helper block in Grasstown always spawns when it is supposed to
- Fixed: Freeware no longer crashes when alt-tabbing in fullscreen mode
- Fixed: Teleporter icons in Arthur's House now always appear in the correct order
- Fixed: Music randomization in Outer Wall now works regardless of which way you entered the room
- Added: Ikuyo and kl3cks7r have been added to the ingame credits

## [8.7.0] - 2024-12-02

- Added: When exporting a game fails, for certain cases Randovania will now verify your input files for bad files. This is supported by Metroid Prime and Metroid Prime 2: Echoes.
- Added: Drag and dropping a preset file into the main window now imports it.
- Added: Options to alert the user via flashing the taskbar/playing a sound when generation completes in the Preferences menu.
- Added: Show confirmation dialog when deleting a world in Multiworld.
- Added: Show confirmation dialog when closing the main window or multiplayer session window while generation is in progress.
- Fixed: When editing the preset description after another change in a preset, the cursor position is now retained.
- Fixed: Closing the multiplayer session window while generation is in progress will now abort the generation.

### Door Lock Randomizer

- Added: Experimental option that changes Door Lock Rando so that when determining which types a door can be randomized into, the algorithm searches for either side of the door using the resolver. This means some doors are more likely to have locks on them. Generation will also be faster.

### AM2R

- Changed: DNA hints are now sorted. If the DNA is for your own world, it is sorted based on the region, otherwise alphabetically based on the World name.

### Metroid Dread

#### Logic Database

##### Burenia

- Added: In Main Hub Tower Bottom: Get from Water Space Jump Platform to Alcove Across Grapple Block with just Gravity Suit and Movement (Beginner).
- Added: In Main Hub Tower Bottom: Get from Alcove Across Grapple Block to Door to Energy Recharge South with Gravity Suit, Morph Ball and Single-wall Wall Jump (Intermediate).

##### Dairon

- Changed: In Early Grapple Room: The second Slide Jump has been upgraded from Beginner to Advanced.
- Changed: In Early Grapple Room: Using Cross Bomb to cross the right gap is now under Movement (Beginner).
- Changed: In Early Grapple Room: It is now logical to get from the Door to Transport to Artaria to Door to Early Grapple Access by using just Movement (Beginner) to jump off the slope and into the tunnel, then jump into the tunnel at the end.

##### Ferenia

- Added: Wall Jump (Beginner) to get from Cold Room (Storm Missile Gate) to Wave Beam Tutorial.
- Changed: Opening the Storm Missile Gate in Cold Room now requires Screw Attack.
- Changed: Getting back to the door to Energy Recharge Station after opening the Storm missile Gate now accounts for needing two units of Power Bomb ammo.

### Metroid Prime

- Added: A feature that removes the Boost Ball bars obstacle in Tallon Overworld's Great Tree Hall, allowing free movement between the lower and upper levels of the room.
- Changed: Damage Reduction for Starter Preset and Moderate Challenge is now set to Additive.
- Changed: Missile Blast Shields have received some Quality of Life changes: they now automatically open the door when broken, even from behind, as well as being two-way if the opposite side was a normal door.
- Fixed: Setting Screen Brightness in the cosmetic settings mismatching with what appears in-game.

#### Logic Database

- Changed: The Varia-only heat reduction is now done via a miscellaneous resource rather than being patched at runtime.
- Changed: Going through Morph Ball Doors doesn't require the ability to shoot a beam anymore.

##### Tallon Overworld

- Added: Reverse Frigate now requires Knowledge (Beginner) in every room where the door usually requires activating Thermal Conduits from the other side.

### Metroid Prime 2: Echoes

- Removed: The "Fewest Changes" preset was removed.

#### Logic Database

- Fixed: All Seeker Doors without Seekers tricks have been moved into the dock override section thus allowing the corresponding doors to get shuffled in door type rando. To find the requirements of a seeker skip, look in the description of the corresponding dock node in the data visualiser.

### Metroid: Samus Returns

- Fixed: When Arachnus is configured to be the final boss, logic now requires collecting all DNA.

## [8.6.1] - 2024-11-03

- Fixed: Exporting Metroid Prime 2: Echoes games when the "Coin Chest" model is used now works.

## [8.6.0] - 2024-11-01

- Changed: The "Customize Preset" window has been given a visual overhaul.
- Changed: Filtering in the Generation Order tab is now case-insensitive.
- Changed: The Area View of the Data Visualizer now always has a dark gray background to help with readability.
- Changed: The progress bar in the Main Window and Game Details window is now in a status bar and only displayed when relevant.
- Fixed: When an error during exporting occurs, the progress bar will now reset.

### Resolver

- Fixed: Some seeds being considered impossible when finding a progressive item in an area where a later item in the progressive chain is required to leave.

### AM2R

- Changed: Adjusted the spacing of the Hints and Goal entries to be more consistent with other entries.
- Fixed: An error appearing when going to the Pipe rando preset page with the Depths pipes disabled.

#### Logic Database

- Fixed: The Hideout<->Bubble lair Depths pipes being on the wrong layer.

##### Golden Temple

- Fixed: Guardian Arena: IBJing up to Guardian Storage now requires Morph Ball.

##### Hydro Station

- Fixed: Breeding Grounds Entrance: Using Mid Air Morph to get to the upper part now requires Morph Ball.

##### Industrial Complex

- Fixed: Senjoo Settlement: Using Morph Glides to go from the Gamma Nest to the exterior now requires Morph Ball.

##### The Tower

- Fixed: Tower Exterior South East: Getting to the upper Gamma Nest ledge with Shinesparking and Morph Ball now requires a Beginner Morph Glide instead of an Intermediate Mid Air Morph and also requires Morph Ball.
- Fixed: Tower Exterior North East: Getting to the Plasma Beam Chamber Access door from below with Morph is now correctly classified as a Morph Glide instead of a Mid Air Morph and also requires Morph Ball.
- Fixed: Tower Exterior North East: Getting to the Save Station from the Zeta tunnel with Morph is now correctly classified as a Morph Glide instead of a Mid Air Morph and also requires Morph Ball.
- Fixed: Exterior Zeta Nest East Access: IBJing to the ceiling to get across from the Zeta Nest to the Exterior requires Infinite Bomb Propulsion.

##### Distribution Center

- Fixed: Distribution Center Exterior East: Climbing the room with High Jump and Morph Gliding now requires Morph Ball.
- Fixed: Distribution Facility Tower East: Morph Gliding over the little gap at the top now requires Morph Ball.
- Fixed: Distribution Facility Tower East: Walljumping and Morph Gliding from the bottom pipe to the middle pipe now requires Morph Ball.
- Fixed: Ice Beam Chamber Access: Mid Air Morphing into the pipe now requires Morph Ball.

##### The Depths

- Fixed: Bubble Lair Shinespark Cave: Climbing the upper part of the room with Walljumps and Morph Glides now requires Morph Ball.

##### Genetics Laboratory

- Fixed: Laboratory Entrance: Climbing the room with Walljumps and Morph Glides now requires Morph Ball.
- Fixed: Laboratory Spiked Hall: Morph Gliding across the room now requires Morph Ball.

### Cave Story

- Changed: The Objective preset entry doesn't enforce a minimum size anymore.
- Changed: Adjust spacing on the HP preset entry.

### Metroid Dread

- Fixed: Common case where an invalid input RomFS was considered valid.

### Metroid Dread

#### Logic Database

##### Ferenia

- Changed: The trick to pull the Grapple Block in Energy Recharge Station (Gate) using only Power Bombs to break the Bomb Blocks has been upgraded to Movement (Intermediate).
- Changed: The trick to pull the Grapple Block in Energy Recharge Station (Gate) using only Normal Bombs to break the Bomb Blocks has been upgraded to Movement (Advanced).

### Metroid Prime
- Added: The Data Visualizer now shows an Area View.
- Changed: Artifact, Phazon Suit, and Missile Expansion generation weights adjusted resulting in more even item-location probability distribution.

#### Logic Database

- Added: 3 Videos added to the logic database.

##### Chozo Ruins

- Added: In Furnace: Add comments that the standable climb up the spider track does not work on PAL.
- Added: In Furnace: Add Bomb Space Jump method for climbing the spider track on the West Furnace side.

##### Impact Crater

- Added: In Metroid Prime Lair: Require Combat Visor for Essence fight unless Invisible Objects is set to Advanced.

##### Tallon Overworld

- Added: In Tallon Canyon: Climb to the top of the half-pipe via one of the following: Intermediate Standable, Beginner BSJ, Intermediate Dash, or Intermediate Slope Jump.
- Added: In Tallon Canyon: Beginner Knowledge to break blocks with Power Bombs.
- Added: In Tallon Canyon: Advanced Wall Boost to climb the room from Gully.
- Added: In Gully: Beginner Standables to climb the room.

### Metroid Prime 2: Echoes

- Added: Colorblind-friendly textures for Main Gyro Chamber.
- Changed: Updated tournament winners scan text for Echoes 2024.

### Metroid: Samus Returns

- Added: Multiworld and item tracker support for console.
- Fixed: Rare case of the connector not being able to reconnect until Randovania is restarted.
- Fixed: Speed Booster offworld not displaying correctly for Metroid Dread.
- Fixed: Map tracker could not be opened if the final boss is Ridley.
- Changed: The preset entry for Aeion and Energy are now combined into one.
- Changed: The preset entries for the Goal and Hints don't enforce a minimum size anymore.
- Changed: Adjust spacing on the Elevator preset entry.
- Changed: Instead of a path to the RomFS, you now need to provide a decrypted 3ds, cia, cxi or app rom file.
- Removed: Requirement to provide the ExHeader for multiworld.
- Removed: Selection of PAL or NTSC region. This is automatically determined by the provided rom file.

## [8.5.0] - 2024-10-01

- Fixed: Improved server performance when importing/generating games with a huge number of worlds.

### AM2R

- Added: 1 more joke hint
- Fixed: A joke hint showing as two joke hints.

### Metroid Dread

#### Logic Database

##### Artaria

- Added: Various individual means of using Speed Booster to climb EMMI Zone Spinner from the Tunnel to White EMMI Area, using Speed Booster Conservation, and a choice between Normal Bombs, Cross Bombs and Spin Boost.
- Fixed: Logic now accounts for the need to escape through the doors after pulling open the EMMI Zone Spinner with Grapple Beam.
- Removed: Using Speed Booster to climb the EMMI Zone Spinner Room from the Door to White EMMI Arena (Power).

##### Ghavoran

- Added: In Super Missile Room: Intermediate Single-wall Wall Jump to reach Tunnel to Super Missile Room Access.

### Metroid: Samus Returns

- Added: Option to change the final boss to be Arachnus, Diggernaut, Metroid Queen, or Proteus Ridley (default).
- Changed: The DNA counter on the HUD now counts down to 0 from the amount DNA that is required to access the final boss instead of counting up to 39.
- Changed: The automatic item tracker now shows the collected DNA out of the required DNA.

## [8.4.0] - 2024-09-04

- Changed: When replacing a preset in a multiworld session, the user playing the world will now be unmarked from being ready.
- Fixed: The "Last Activity" text on the Multiplayer Session window is not aligned properly.

### AM2R

- Changed: The preset settings have been reordered to be more sensible.
- Changed: Flipping the game horizontally/vertically is not an unsupported option anymore.
- Fixed: Damage Reduction now functions correctly when more than 1 copy of a suit or more than 2 progressive suits are shuffled in the pool.
- Fixed: The seed hash on the ending screen will not clip anymore

### Cave Story

- Fixed: The explanation text in the objective tab no longer refers to a 100% objective that does not exist.

### Metroid Dread

- Added: Freesink can be enabled in a preset's Game Modifications -> Other tab. A more detailed description of this change can be found in the description. This option is **not** accounted for in logic.

#### Logic Database

##### Artaria

- Changed: The door that is locked by both Super Missile and Charge Beam is now using lock overrides. This ensures that the requirements of these locks are both respected by logic when randomizing Doors and this door is unchanged.

##### Cataris

- Added: Pseudo Wave Beam (Intermediate) to break the Blob above Blue Teleportal with Diffusion Beam.
- Added: Breaking the Blob above Blue Teleportal from the bottom of the lava, Knowledge (Beginner)
- Fixed: The Power Bomb requirement to reach the Blue Teleportal from above was circumvented when breaking the Blob from the left side of the wall.

##### Ferenia

- Removed: Getting the Missile Tank Pickup in Space Jump Room using Normal Bombs and Speed Booster.

### Metroid Prime

- Fixed: Underwater screen effect persisting after traversing backwards through Biotech Research Area 1
- Fixed: [JP/PAL] Reverse Lower Mines setting impassible at Metroid Quarantine B
- Fixed: [Experimental] Item Position Rando fixes: Scan visibility through walls and Artifact Temple/Burn Dome positions
- Changed: Cosmetic improvements to Impact Crater's dead bosses 2nd pass layer

### Metroid: Samus Returns

- Added: Changing the volume of the music and background ambience is now possible via cosmetic options.
- Added: Option to have more Metroid DNA placed than required.
- Changed: Area 6 - The Door to Chozo Seal West Intersection Terminal from Crumbling Stairwell is excluded from Door Lock Rando.
- Changed: The Gullugg next to the DNA Chozo Seal in Area 6 - Crumbling Stairwell has been removed.
- Fixed: The spawn point in Area 1 - Spider Ball chamber not working correctly.

#### Area 3 Metroid Caverns

- Fixed: The Grapple block between Letum Shrine and Gravitt Garden can now be removed from both sides.

## [8.3.0] - 2024-08-02

- Changed: Reduced some visual noise in the main window and customize preset window.
- Changed: Don't show unnecessary lines on Door Lock and Teleporter rando customization tabs.
- Changed: Clarified the description for the "Two way, between regions" transporter mode.
- Fixed: In multiworld sessions, creating a new world with a preset with unsupported features is now properly rejected.
- Fixed: The "Users and Worlds" tab on the Multiworld Session window is now easier to select.

### AM2R

- Added: 10 more joke hints have been added.
- Added: Progressive pickups can now be configured to be placed vanilla.
- Added: The first log entry in the game now displays a history of the collected items.
- Added: Multiworld generation now warns when chaos settings are enabled.
- Added: Cosmetic option to randomly color shift tilesets or backgrounds.
- Added: Configurable Damage Reduction for suits.
- Added: The seed hash will be displayed on the clear screen as well.
- Added: Options for flipping the gameplay vertically and horizontally.
- Added: The following offworld sprites have been added: Charge Beam, Energy Tank and Missile Expansion for Prime 1, Missile Launcher for Samus Returns.
- Changed: The offworld sprite for Prime 1 Bombs has been changed to better fit with the existing artstyle.
- Changed: When "Skip Gameplay cutscenes" is on, the Tower activation cutscene will also be skipped.
- Changed: On the Starter Preset, Screw Attack's priority has been changed to be `Low`.
- Changed: The Septogg in Breeding Grounds 3 South Gamma will now spawn instantly after defeating the Gamma.
- Changed: A warning will be shown when having Queen Metroid-Locked Doors as a target in Multiworlds.
- Changed: In a generated game, every joke hint will now be unique.
- Changed: When the DNA hint setting is set to `No hints`, joke hints will now also be shown, instead of the same generic text.
- Fixed: The Tower - Dark Maze now has the correct light level.
- Fixed: Industrial Complex - Breeding Grounds Fly Stadium Access now has the correct light level.
- Fixed: Exporting a game after a Music Rando game now properly deletes all randomized songs.
- Fixed: The Baby now requires all DNA in order to be collected again.
- Fixed: When using Door Lock rando, doors in boss rooms will not close instantly when stepping into the room, but instead stay open until the proper event starts.
- Fixed: Doors in boss rooms will not lock again when reentering the boss room after the boss was defeated.
- Fixed: In Door Lock Rando, when doors unlock in Genetic Laboratory rooms, they will now properly switch to ammo doors rather than switching to blue doors.
- Fixed: The softlock prevention in Super Missile Chamber now doesn't have a shot block overlapping with a crumble block.
- Fixed: In Door Lock Rando, if another Water Turbine has been destroyed, it will now not cause the original Water Turbine in Hydro Station to get destroyed.

#### Logic Database

##### The Tower

- Added: Ext. Zeta Nest East Access now has an IBJ (intermediate) + Knowledge (Beginner) + Spider method of crossing the room from the right.
- Added: Gamma Nest West Access now has an IBJ (intermediate) + Knowledge (Beginner) + Spider method of crossing the room from center to right.
- Fixed: Ext. Zeta Nest East Access now has corrected Morph Ball requirements and trick types.
- Fixed: Ext. Zeta Nest West Access now has corrected Morph Ball requirements and trick types.
- Fixed: Ext. Gamma Nest NE Access now has corrected Morph Ball requirements and trick types.
- Fixed: Ext. Zeta Nest West Access now has corrected Morph Ball requirements and trick types.

### Metroid Dread

- Fixed: The option to hide scans with Nothing data now behaves as expected.
- Fixed: Seeds with more than 3 starting Energy Parts can be exported and played.
- Fixed: The "start the game with the X released" option now also mentions Experiment Z-57.

#### Logic Database

##### Burenia

- Added: Use Pseudo Wave Beam (Intermediate) with Diffusion Beam to break the Early Gravity Blob through the wall.
- Fixed: The Early Gravity Speed Booster puzzle now correctly requires Speed Booster Conservation set to Beginner.
- Removed: Using Water Bomb Jumps to reach the Blob Alcove in Gravity Suit Tower.

##### Cataris

- Changed: The fight with Experiment Z-57 now requires more resources
  - Charge Beam changes
    - Using just Charge Beam has been upgraded to Combat (Intermediate)
    - Using Charge Beam with beams dealing at least 75 damage satisfies Combat (Beginner)
    - Using Charge Beams with beams dealing at least 120 damage is in logic with no tricks.
  - Health changes
    - When dodging the later attack without Flash Shift or a Spin Jump, 250 Energy is required
    - The fan phase requires a Spin Jump or Combat (Intermediate) with 300 Energy.

### Metroid Prime

- Changed: Updated tournament winners scan text
- Fixed: Crash in Central Dynamo/Quarantine Access A due to the memory from extra blast shields
- Fixed: Crash in Deck Beta Security Hall due to the memory from extra blast shields and auto-loads
- Fixed: Non-NTSC 0-00 Ruined Courtyard thermal conduit patch exploit where Super Missiles could be skipped
- Fixed: Upper Research Core door forcefield having the wrong color/vulnerability when a custom blast shield is placed
- Fixed: Upper Research Core door opening if a custom blast shield is destroyed while the door is unpowered
- Fixed: Export error when using (deprecated) Major cutscene skips
- Fixed: Shorelines lighthouse cutscene skip not working if the player had visited the save station
- Fixed: Missing black bars in the Elite Research bottom platform activation cutscene
- Fixed: Black bars sometimes disappearing prematurely in the Chozo Ice Temple cutscene
- Fixed: Missing screen fade-in from Arrival cutscenes in Transport to Chozo Ruins East and Transport to Tallon Overworld South when skipped
- Fixed: Ghost music in Furnace not playing when coming from Energy Core

#### Logic Database

- Fixed: When elevators are shuffled one-way (cycles/replacement/anywhere), and an elevator leads into the Ship on uncrashed Frigate Orpheon, coming back now properly needs Parasite Queen defeated.

##### Chozo Ruins

- Added: Ruined Shrine NSJ climb now has both NTSC and non-NTSC versions documented.

##### Phazon Mines

- Fixed: Added back the item requirements to Mines Security Station Barrier after they were accidentally removed.

### Metroid Prime 2: Echoes

- Added: FAQ for Sanctuary Entrance Kinetic Orb Cannon.

#### Logic Database

##### Temple Grounds

- Added: Great Wind Chamber terminal fall to the morph cannon now has standable terrain (beginner) and is documented.

##### Torvus Bog

- Fixed: Transit Tunnel East: Getting from Door to Training Chamber to Door to Catacombs without Gravity Boost now requires Morph Ball.

### Metroid: Samus Returns

- Added: Cosmetic option to shuffle music either by song type or full shuffle.
- Added: More starting locations have been added for all areas.
- Added: Progressive pickups can now be configured to be placed vanilla.
- Added: New generic offworld items for Missiles, Beams, and Suits in multiworld.
- Added: A unique icon for major items on the map.
- Changed: Room Names on the HUD are now enabled by default.
- Changed: Power Bomb drop rates have been bumped to 20% from 10-15% for nearly all enemies.
- Changed: The music in Surface West now plays the Surface East - Landing Site theme if you do not have the Baby and all DNA collected.
- Changed: The Aeion orbs after collecting major upgrades has been restored.
- Changed: Beams have been rebalanced against Diggernaut.
- Fixed: The hidden area in Area 7 - Spider Boost Tunnel South not being removed fully.
- Fixed: Negative Metroid count if defeating the Larva Metroids in reverse.
- Fixed: Visual bug where Samus would display incorrectly after reloading to checkpoint from a boss fight.
- Fixed: The pickup from Arachnus no longer faces the screen when it spawns.

#### Logic Database

##### Area 1

- Added: Destroyed Armory - Reach the pickup by doing a Damage Boost (Advanced) off the Gullugg, along with Precise Aiming (Beginner), Single-Wall Wall Jump (Intermediate), and Unmorph Extend (Advanced).
- Added: Temple Exterior
    - Video for the Melee Clip to access Exterior Alpha Arena from the tunnel.
    - Methods to climb the right side of the room to the door and to the top:
        - High Jump Boots, Damage Boost (Advanced), Super Jump (Hypermode).
        - High Jump Boots, Super Jump (Expert), Unmorph Extend (Advanced).
        - Single-Wall Wall Jump/Wall Jump (Intermediate) and either High Jump Boots, Ice Beam (Intermediate), or Damage Boosts (Advanced).
- Fixed: Inner Temple West Hall - Reaching Door to Inner Temple Save Station properly requires Morph Ball on the Unmorph Extend paths.

##### Area 4 Central Caves

- Added: Amethyst Altars - Reach the pickup with Spider Ball, Single-Wall Wall Jumps (Expert), and Movement (Advanced).

##### Area 5 Tower Exterior

- Added: Tower Exterior
    - Reach the door to Zeta Arena Access with High Jump Boots, Single-Wall Wall Jumps (Beginner) and either Super Jump (Intermediate) or Unmorph Extend (Intermediate).
    - Reach the center top of the tower with High Jump Boots, Single-Wall Wall Jump (Intermediate), Super Jump (Advanced), Unmorph Extend (Advanced), and Movement (Advanced).
    - Reach the top ledge to Gamma+ Arena Access with High Jump Boots and Ice Beam, and either Charge Beam (Intermediate), Phase Drift (Advanced), or nothing extra (Expert).

##### Area 7

- Added: Omega Arena South Access
    - Reach the pickup with Bombs and a Bomb Launch (Diagonal Bomb Jump (Advanced)).
    - Reach the door to Omega Arena South by freezing the Gullugg and using High Jump Boots or Super Jump (Advanced).

## [8.2.1] - 2024-07-05

### AM2R

- Fixed: The Tower is now properly unlit when it hasn't been activated, and lit when it has been activated.

### Metroid Dread

- Fixed: Added missing dependency for Storm Missile Doors, which could crash the game when visiting a region where there was no other door that used the Super Missile Door as a base.

### Metroid: Samus Returns

- Changed: The hidden area obstruction before Diggernaut in Area 6 has been removed.
- Fixed: Hidden area obstructions not being properly removed.
- Fixed: An issue where items collected in Surface West weren't being sent in Multiworld.

## [8.2.0] - 2024-07-03

- Added: When generating for a multiworld, certain error messages now mention the names of relevant worlds.
- Added: When generating for a multiworld, all mentions of a world now use the world's name.
- Added: "Export all presets" option under multiworld session Advanced Options.
- Added: Credits spoiler log now mention if one of the items was randomly placed as a starting item.
- Added: Warn when generating a game with Door Lock Randomizer in Types Mode and Permanently Locked doors are set as a valid option.
- Added: Rdvgame files now contain a checksum, in order to detect if invalid files were user-modified.
- Added: Metroid Samus Returns racetime.gg rooms are now viewable in the racetime.gg browser.
- Changed: Significantly improved the performance of uploading a game to multiworld session, as well as downloading the spoiler.
- Changed: The Receiver/Provider world selector in the History tab is now sorted.
- Changed: The dropdown to select a connector is now sorted alphabetically.
- Fixed: When opening the window to select a preset for Multiworld sessions, it will not show placeholder text anymore.

### AM2R

- Added: Chaos Options to randomly make a room dark, submerged in water or submerged in lava.
- Added: 10 Videos added to the logic database.
- Fixed: Dread's Wide Beam will now show as a Wide Beam sprite instead of a Spazer Beam sprite.
- Fixed: A crash when in Door Lock Rando, a Research Site Hatch was shuffled to become a Research Site Hatch.

#### Logic Database

##### Distribution Center

- Added: Facility Storage Spiked Path: It is now possible to cross the rooms with Wall Jumps and Intermediate Zips.
- Fixed: Pipe Hub Access: Solving the EMP Puzzle is not possible to do with Power Bombs anymore.
- Fixed: Zipping across in Serris Arena now requires Morph Ball.

##### Hydro Station

- Changed: Breeding Grounds Entrance: The Walljump that's used to get to Breeding Grounds Save Station with a Damage Boost is now Intermediate instead of Expert.

##### Industrial Complex

- Fixed: Spiky Shaft: It is now not trivial anymore to go between the top left door and the top right door.

##### The Depths

- Added: Bubble Lair Shinespark Cave: Expert Walljump and Intermediate Morph Glide option to climb the room as well as a video demonstration.
- Changed: Hideout Omega Nest: Getting past the Omega is now Movement Intermediate with Space Jump, and Movement Advanced with Spider Ball.

### Metroid Dread

- Added: Progressive pickups can now be configured to be placed vanilla.
- Changed: The water in Early Cloak Room in Artaria will disappear after the blob is broken, instead of flooding the lower section with the tunnel.
- Changed: Water will no longer appear in First Tutorial after using the water device in EMMI Zone Hub in Artaria.
- Changed: Prime 1's Missile Launcher now shows up as a Missile Tank.
- Fixed: Entering Intro Room in Artaria will no longer cause long loads or crash the game.
- Fixed: The Navigation Station in Itorash now has a map icon.
- Fixed: The Thermal Gate blocking the Morph Launcher to Experiment Z-57 now has a map icon.
- Fixed: The transport in Ghavoran - Flipper now shows the destination on the minimap icon.

#### Logic Database

##### Cataris

- Fixed: Moving Magnet Walls (Tall) now uses the correct lava button event for the magnet surfaces.

##### Hanubia

- Changed: The Door to Orange EMMI Introduction is excluded from Door Lock Rando.

### Metroid Prime

- Fixed: Typo on the Quality of Life preset tab.
- Changed: Open Map can be used with Elevator Randomization (Unvisited rooms do not reveal their name. Unvisited Elevators do not reveal their destination.)

#### Logic Database

##### Chozo Ruins

- Fixed: Removed redundant connection to Hive Totem.

##### Tallon Overworld

- Fixed: Overgrown Cavern now has the correct node marked as player spawn.

### Metroid Prime 2: Echoes

- Added: Progressive pickups can now be configured to be placed vanilla.

### Metroid: Samus Returns

- **Major** - Added: Multiworld and automatic item tracker support for Citra.
- Added: New door types: `Access Open` and `Lightning Armor`. Access Open adds new doors to most 3-Tile high open transitions, which can then be shuffled. Lightning Armor doors can be opened with a Melee while having Lightning Armor enabled.
- Added: Option to configure if heated rooms or lava deals constant instead of scaled damage.
- Added: If you don't have the Baby Metroid, a configurable hint is now displayed in the textbox after collecting all DNA.
- Changed: The popup when collecting an item has been removed, and has been replaced with a message that does not interrupt gameplay.
- Changed: Item icons on the map will now show the icon of the pickup instead of the open circles. Powerups and Nothings currently share the same icon. Hidden Pickups will still show up as open circles.
- Changed: When collecting a Reserve Tank, the HUD will now properly update instead of disabling the bottom screen.
- Changed: Some "hidden area" obstructions have been removed in the following areas to improve visibility in certain sections: Area 1, Area 3 Factory Exterior, Area 4 Central Caves, Area 7.
- Changed: Area 1 - Inner Temple East Hall: The top crumble block no longer respawns to help prevent a possible softlock in Door Lock Rando.
- Changed: Area 4 Crystal Mines: The upper door in Mines Entrance can now be shuffled in Door Lock Rando.
- Changed: The description for the `Missile Reserve Tank` is now more explicit about when it can be used.
- Fixed: When exporting a new seed, any leftover data from previous seeds will be deleted.
- Fixed: If progressives are enabled, the models for Wave Beam and High Jump Boots now face right to be more recognizable.
- Fixed: Beam Doors are no longer mismatched with the door they are attached to, which would prevent certain doors from being opened.
- Fixed: Crash when defeating the Larva Metroids in reverse.
- Fixed: Typos in `Patches` tab regarding area names.

#### Logic Database

##### Area 5 Tower Exterior

- Fixed: Picking up `Missile Tank (Top)` from the top of the room now requires Bombs.

## [8.1.1] - 2024-06-08

### Metroid Prime

- Fixed: Arboretum - Gate not staying open on room reload if the gate cutscene was skipped
- Fixed: Sunchamber - Artifact unveil cutscene black bars not going away

## [8.1.0] - 2024-06-04

- Changed: In Item Pool tab, improved the presentation for configuring ammo.
- Changed: Error messages have been made more detailed if Randovania is unable to connect to Dolphin.
- Fixed: Events followed by pickups are now better weighted during generation.
- Fixed: During generation, the starting health is now properly accounted for when deciding how many Energy Tanks (and similar) are needed for a requirement.
- Fixed: Text in the Customize Preset window's Randomizer Logic > Generation tab is now game-neutral.
- Fixed: Items placed before standard generation now respect vanilla item placement settings to not assign two items to one location.
- Fixed: The Spoiler Playthrough tab is now hidden when creating a game with minimal logic, as it's not a reliable source on determining whether a seed is beatable.
- Fixed: Locked/Disabled Doors will, in addition to checking if you can reach the backside of the door, also check if you can leave from there.
- Fixed: Games that support randomisation of any type of transport with the "Two-way, between regions" mode now ensure that all regions are reachable.

### AM2R

- **Major** - Added: Transport Pipe randomizer. If enabled, it will change where Transport Pipes lead to.
- **Major** - Added: Long Beam, Walljump Boots and Infinite Bomb Propulsion have been added as items.
- Added: It is now possible to have a seperate shuffled amount and required amount of DNA.
- Added: Exposed Metroid Queen-Locked doors for Door Lock Rando.
- Added: Exposed Open Transitions for Door Lock Rando. Shuffling these in, will place Doors on all 4-Tile high transitions.
- Added: All Bosses now drop Power Bombs.
- Added: The following sprites have been added: Spider Ball for Prime 1, Missile Launcher, Speed Booster Upgrades and Super Missile Launcher for Dread.
- Changed: The following sprites were changed in order to fit more with AM2R's art style: Ice Missiles and Storm Missiles for Dread, Annihilator Beam, Dark Suit, Dark Visor, Echo Visor, Light Suit and Progressive Suit for Echoes, Gravity Suit, Phazon Suit and Varia Suit for Prime 1.
- Changed: The hints are now in color.
- Changed: The sprites for the EMP doors have been changed to be more distinct.
- Changed: When Doors are shuffled over Research Site Hatches, they are now not obscured by the rock background.
- Changed: The Starter Preset now has `Unlock Genetics Laboratory Doors` enabled.
- Changed: The Starter Preset now has Progressive Jumps and Progressive Suits enabled.
- Fixed: When Research Site Hatches are shuffled to Ammo doors (Missile, Super Missile, Power Bomb), they will now get unlocked automatically when going through them.

#### Logic Database

##### Distribution Center

- Changed: Dual Gammas: Fighting them without Gravity Suit now requires intermediate combat instead of beginner.
- Changed: Dual Gammas: Fighting them with Charge Beam now requires you to be able to climb the platforms in the room.
- Fixed: Gravity Area Trapdoor: Shinesparking up is now impossible on Door Lock Rando.
- Fixed: Gravity Area Shaft: Shinesparking up is now impossible on Door Lock Rando and also properly accounts for Missiles.

##### Genetics Laboratory

- Added: Waterfalls Exterior: Hypermode option of climbing the room with Walljumps and Morph Glides.
- Fixed: Hatchling Room Underside: Shinesparking up is now impossible on Door Lock Rando.

##### Industrial Complex

- Changed: Upper Factory Gamma Nest: Leaving to the top with Spider Ball or IBJ now requires the Gamma to be dead first.
- Changed: Upper Factory Gamma Nest: Leaving to the top with only Walljump is now an Expert Walljump instead of Advanced.
- Changed: Upper Factory Gamma Nest: Leaving to the top with Walljumps and the Septoggs is now an Intermediate Walljump instead of Beginner.
- Changed: Fighting Torizo without any Beam Upgrades is now Advanced Combat.

##### GFS Thoth

- Changed: Fighting Genesis without any Beam Upgrades is now Expert Combat.

##### Golden Temple

- Added: Golden Temple Exterior: A video for the Walljump to Exterior Alpha Nest.

##### The Tower

- Changed: Tower Exterior South East: Shinesparking up to the cliff near the Gamma Nest has been changed from a beginner shinespark to an intermediate one.

### Cave Story

- Added: 60fps can be enabled for Freeware by setting the appropriate value in the `settings.ini` file next to the executable after an export.
- Changed: When playing a Multiworld, Windows will not show a Firewall prompt anymore to allow the game.
- Fixed: Cave Story Tweaked now runs on the Steam Deck.

### Discord Bot

- Changed: The website command now points to `https://randovania.org` rather than `https://randovania.github.io`.

### Metroid Dread

- Changed: The Morph Launcher leading to Experiment Z-57 will no longer cause Thermal Doors to temporarily be closed.
- Changed: The exporting dialog now links to a guide that explains how to dump the RomFS.
- Changed: In the preset energy tab, the explanation of environmental damage being non-logical is now less misleading.
- Changed: When transports are randomized, the room names will now always be displayed on the HUD for rooms containing transports, regardless of cosmetic settings.
- Fixed: Typo on the exporting dialog.
- Removed: The `Ryujinx (Legacy)` option for exporting has been removed. The `Ryujinx` option should be used instead.

#### Logic database

- Added: New trick: Climb Sloped Surfaces.

#### Artaria

- Added: Wall Jump (Beginner) is now an option for reaching the bottom part of the slope in EMMI Zone Spinner.
- Added: In Waterfall: Getting from Tower Middle to Door to Behind Waterfall with Phantom Cloak and Climb Sloped Surfaces (Advanced).
- Changed: Climbing the slope in EMMI Zone Spinner with Spin Boost has been reclassified from Movement to Climb Sloped Surfaces.
- Changed: Using Speed Booster to climb the slope in EMMI Zone Spinner has been reclassified to Speed Booster Conservation.
- Changed: In Waterfall: Getting from Tower Middle to Door to Behind Waterfall with no items has been reclassified from Movement (Advanced) to Climb Sloped Surfaces (Expert).
- Changed: In Waterfall: Getting from Right of Rotatable to Tower Middle  with Spin Boost now requires Climb Sloped Surfaces (Beginner).

#### Burenia

- Changed: Using Flash Shift to get the Missile Tank Pickup in Main Hub Tower Top now requires tricks, either Movement (Beginner) with 3 Flash charges, Climb Sloped Surfaces (Intermediate) with 2 Flash chargers, or Wall Jump (Beginner) and Climb Sloped Surfaces (Beginner) with 1 Flash Charge.

##### Dairon

- Added: Door Types for the two Dairon Power Events for future-proofing (not the Missile or Wide doors) and updated the relevant connections.
- Added: Using Stand on Frozen Enemies trick to get the item in Big Hub, using either Flash Shift or Spin Boost.

##### Ferenia

- Added: Climb Sloped Surfaces (Intermediate) with Flash Shift to reach the pickup in Pitfall Puzzle Room, with 2 Flash Charges.
- Added: Climb Sloped Surfaces (Beginner) with Flash Shift to climb the slope at the bottom of Speedboost Slopes Maze, with 1 Flach Charge.

##### Ghavoran

- Changed: Climbing to the pickup at the top of Spin Boost Tower using Flash Shift has been reclassified from Climb Sloped Tunnels to Climb Sloped Surfaces.
- Changed: Climbing to the pickup at the top of Spin Boost Tower Using Flash Shit, the Wall Jump has been reduced from Advanced to Intermediate.

### Metroid Prime

- Fixed: The artifact totems now break during the Meta-Ridley fight if less artifacts were required than shuffled
- Fixed: Crashes in several rooms when pressing start to skip cutscene exactly 1 second from the end of cutscene
- Fixed: Crash in certain elevator rooms when warping the moment connecting room(s) finish loading
- Fixed: Incorrect shield texture for vertical **Power Beam Only** doors
- Fixed: Elite Research - Stuttering when loading the room
- Fixed: Mine Security Station - Wave Pirates not dropping down if the player didn't skip the cutscene immediately
- Fixed: Reactor Core - Escape music restarting when leaving the room after Parasite Queen has been killed
- Fixed: Furnace - Ghost elements re-appearing when re-entering the room from East Furnace Access
- Fixed: Main Plaza - Door background texture not rendering on the correct side
- Fixed: Hive Totem - Skipping the cutscene now behaves more accurately as if the cutscene wasn't skipped
- Fixed: Ruined Courtyard - Skipping the cutscene now behaves more accurately as if the cutscene wasn't skipped
- Fixed: Phendrana Shorelines - The item behind the ice can now be collected again with Infinite Speed
- Fixed: Control Tower - Flying Pirates incorrectly flying away from the player when skipping the cutscene
- Fixed: Research Core - Combat Visor being forced after grabbing the pickup on Competitive Cutscene mode
- Fixed: Research Entrance - Softlock if the player kills the pirates before touching the cutscene trigger
- Fixed: Research Entrance - Fog disappearing after clearing the 1st Pass Pirates and before the 2nd Pass Shadow Pirates
- Fixed: Energy Core - Underwater sound incorrectly playing when the player was not underwater
- Fixed: Energy Core - Puzzle music not playing again if the player re-enters the room during the countdown
- Fixed: Ruined Shrine - Beetle music incorrectly continues playing after leaving towards Main Plaza
- Fixed: Save Station B - Incorrectly playing save station music instead of Phendrana music if the player leaves too quickly
- Fixed: Observatory - Projector activation cutscene skip activating the projector twice if the cutscene was skipped late
- Fixed: Observatory - Fixed incorrect music playing when the projector is active
- Fixed: Observatory - Panel activation cutscene incorrectly playing on 2nd Pass when the projector is already active
- Added: New option for suit damage reduction: "Additive", where each suit provides a specific amount of damage reduction
- Changed: The map tracker uses the same names for elevators as when editing a preset
- Changed: Updated tournament winners scan
- Changed: Ventilation Shaft: Cutscene skip no longer waits for nearby rooms to load
- Changed: Mine Security Station: The Wave Pirates now get activated with the same timing, regardless of what death animation the Shadow Pirates play
- Changed: Mine Security Station: Adjusted cutscene trigger so it can't be accidentally skipped
- Changed: Ruined Shrine - Adjusted position of the cutscene skip lock-on point
- Changed: Control Tower - "Doors Unlocked" HUD Memo now shows in Control Tower once the fight is done on Competitive Cutscene mode
- Changed: Ruined Fountain - Morph Ball can no longer get stuck at the bend on the Spider Track
- Changed: Energy Core - Increased the size of the Load Trigger to Furnace Access
- Changed: Hive Totem - Adjusted the Hive Totem scan position to match how it is on PAL
- Changed: Sun Tower Elevator - Cutscene now shows Samus facing the correct direction
- Changed: Observatory - Restored an unused particle effect for the projector
- Changed: Observatory - The projector is now activated on room load, instead of activating immediately after the room loaded
- Changed: Research Entrance - 2nd Pass Shadow Pirates can longer interrupt 1st Pass fight music if they die too slowly
- Changed: Omega Research - Ambient music now resumes when the pirates die instead of when they fully despawn
- Changed: Geothermal Core - The previously invisible ledge connected to Plasma Processing is now always visible

#### Logic Database

##### Magmoor Caverns

- Fixed: Geothermal Core: Various Puddle Spore requirements now require Before Storage Depot B instead of After.

##### Phazon Mines

- Changed: Central Dynamo: Infinite Speed trick no longer requires Knowledge (Advanced)
- Changed: Fungal Hall Access now appropriately requires Plasma
- Added: Mine Security Station: Combat logic for getting Storage Depot A
- Changed: Mine Security Station: Adjusted combat logic to have stricter requirements

##### Phendrana Drifts

- Changed: Temple Entryway: Breaking ice properly requires Plasma/Wave/Power

##### Tallon Overworld

- Changed: Root Cave: NSJ climb connects to a skybox which connects to the item and Arbor Chamber
- Changed: Root Cave: NSJ climb to item no longer needs Standable Terrain and Invisible Objects has been nerfed to Beginner for the item
- Changed: Root Cave: NSJ climb now appropriately requires Door Lock Rando to be off
- Changed: Root Cave: Combat Dash from Arbor Chamber to item no longer requires X-Ray/Invisible Objects
- Added: Root Cave: NSJ climb now has comments to explain methodology
- Added: Root Cave: Advanced Combat Dash to Arbor Chamber from item that does not need X-Ray/Invisible Objects

### Metroid Prime 2: Echoes

- Fixed: A small typo with "immune" in the energy preset tab.
- Fixed: Seeker Locks without Seeker now properly show all usages when asked for.

### Metroid: Samus Returns

- **Major** - Added: Door Lock randomizer has been added, along with new door types.
- **Major** - Added: Elevator randomizer has been added.
- Changed: DNA hints now just say "DNA" instead of "Metroid DNA".
- Fixed: If no seed was exported at a previous start of Randovania, the export window now shows the correct title ID in the output path for NTSC without having to switch to PAL and back to NTSC.
- Fixed: Removed an incorrect start location from Area 4 Central Caves, which failed when exporting the game.
- Fixed: Typo on the exporting dialog.
- Fixed: Common case where a modified input RomFS was considered being unmodified.
- Fixed: Starting at Area 3 Factory Exterior - Beam Burst Chamber & Tsumuri Station no longer spawns Samus out of bounds.
- Fixed: The Laser Aim cosmetic options UI no longer exports the wrong colors and has been simplified.
- Fixed: The item in Area 7 - Omega Arena South Access no longer disappears after defeating the Omega in Area 7 - Omega Arena South.
- Fixed: Case where Power Bombs would not be disabled when fighting Diggernaut.

#### Logic Database

##### Area 1

- Fixed: Metroid Caverns Hub: Dock to Metroid Caverns Save Station -> Tunnel to Metroid Caverns Save Station now has the correct grouping for the logical paths.

##### Area 3 Metroid Caverns

- Added: Caverns Teleporter East - Reaching the pickup now has correct requirements with High Jump Boots, requiring either a Super Jump (Advanced), Unmorph Extend (Intermediate), or Freezing the Moheek (Intermediate).

## [8.0.0] - 2024-05-01

- **Major** - Added: Metroid Samus Returns has been added with full single player support. Includes random starting locations, some toggleable patches, and more.
- Added: Highlighting nodes in the Map view of the Map tracker will now update the current location.
- Changed: The output after verifying the installation has been made less misleading.
- Changed: Show better errors on Linux and macOS when something goes wrong while trying to open a directory.
- Changed: Improve error handling when exporting presets.
- Fixed: The Map view on the Map tracker will not show doors and generic nodes as being inaccessible if only resources were shown on the Text Map view.

### Resolver

- Fixed: Some cases of seeds being wrongly considered as impossible.

### Discord Bot

- Added: The Discord bot now mentions the game when describing a preset.
- Changed: Experimental games are now only available in the development bot.

### AM2R

- Added: 1 joke hint.
- Changed: All ammo tanks are now consistently being referred to as "Tanks" rather than "Expansions".

#### Logic Database

- Changed: Zipping from destroyable objects with Missiles is now rated as Expert.

##### Hydro Station

- Fixed: Varia Chamber Access: Logic will not expect you to Infinite Bomb Jump with only Power Bombs to get to the item anymore.
- Fixed: Inner Alpha Nest South: It's not logical anymore to get the Missile tank with only Walljumps and Mid-Air Morphs.
- Added: Inner Alpha Nest South: A video link to get the Missile Tank with a Morph Glide.

### Cave Story

- Fixed: If the objective has been set to the bad ending, then the Explosive will be in its vanilla location, rather than not being shuffled at all.
- Fixed: King does not have a third ear anymore when using him as a player sprite.

##### Sand Zone

- Fixed: Sand Zone: Breaking the blocks now properly accounts for having either Missile Launcher or Super Missile Launcher.
- Fixed: Sand Zone: Breaking the blocks to go from the Sunstones to before the omega fight now properly accounts for killing enemies to farm Missiles.
- Fixed: Sand Zone: Reaching the Storehouse now expects you to have a weapon on trickless instead of the ability to fly.
- Added: Sand Zone: Breaking the blocks near the Storehouse is now accounted for with Missiles/Bubbler.
- Added: Sand Zone: Collecting the running puppy now expects you to either kill the Armadillos, or avoid them via intermediate Pacifist strats.

### Metroid Dread

- Added: Linux and macOS now have the Ryujinx exporting option available.
- Changed: The Missile Tank pickup in Invisible Corpius Room in Artaria has been moved to the left so that it won't overlap with the door in Door Lock Rando.
- Changed: There is now a thermal gate preventing players from entering the Experiment Z-57 fight without activating the nearby thermal first.
- Fixed: The `Hints Location` tab no longer refers to Prime 2 when describing where the hints are placed.
- Fixed: Customizing a preset where EMMI and Bosses were turned off for DNA placement won't have the DNA slider be initially enabled.
- Fixed: A `drive letter` typo in the exporting window.
- Removed: The FAQ entry stating that only the English language is supported has been removed, as all languages are patched since version 7.4.0.

#### Logic database

##### Cataris

- Added: Pseudo Wave Beam (Beginner) to break the blob above Blue Teleportal to Artaria, from the left side of the wall.

### Metroid Prime

- Added: FAQ Entry about non-Superheated rooms
- Added: Exposed "Power Beam Only"-Doors for Door Lock Rando.

#### Logic Database

##### Chozo Ruins

- Changed: Main Plaza: The R-Jump and L-Jump to reach the Grapple Ledge Missile Expansion have been lowered to beginner.

##### Frigate Orpheon

- Added: Biotech Research Area 2 can now be crossed with a Hypermode Wall Boost

##### Magmoor Caverns

- Added: The Sloped R-Jump in Geothermal Core to get to the door to Plasma Processing (commonly referred to as Eagle Jump) is now in logic.

##### Phendrana Drifts

- Added: The jump to the upper pickup in Gravity Chamber now requires an intermediate R-Jump or an Advanced L-Jump alongside the Advanced Slope Jump requirement.

### Metroid Prime 2: Echoes

#### Logic Database

- Fixed: Normal Doors now account for having a beam or Morph Ball Bombs to open.

##### Agon Wastes

- Added: Movement (Intermediate) to get from the center platforms in Central Mining Station to the cannons using Space Jump Boots.
- Added: Screw Attack from the cannons to get the item in Central Mining Station before the Pirate fight.
- Added: Mining Station B - Room Center to Transit Station with Boost Ball, Bombs, BSJ (Intermediate), and Standable Terrain (Intermediate).
- Fixed: The video link for the Expert Slope Jump in Central Mining Station now links to a working video.
- Fixed: Mining Station B - Room Center to Transit Station now properly requires Boost Ball and Standable Terrain (Intermediate) for the No Space Jump Post-Puzzle path.

## [7.5.0] - 2024-04-01

- Added: Command line arguments for exporting games. These commands are intended for advanced uses only.
- Fixed: During generation, actions that involves multiple progressive pickups are now properly considered.

### AM2R

- Fixed: Hitting Zetas with Charge Beam works again.

#### Logic Database

##### Distribution Center

- Added: Gravity Area Corridor: Getting the item is now logical via a Charge Bomb Spread. This requires Knowledge Beginner and Movement Intermediate.
- Fixed: Gravity Chamber Access: Going from right to left is now logical with Gravity and Bombs.
- Fixed: Gravity Chamber Access: Going from right to left is not logical anymore with walljumping.

##### Hydro Station

- Changed: Shinesparking from Breeding Grounds Alpha Nest West to Breeding Grounds Overgrown Alley now requires an intermediate Shinespark.
- Fixed: Hydro Station Exterior: It's now impossible for the Water Turbine to shuffle to a Spider Ball door or a Screw Attack door.

##### Industrial Complex

- Added: Industrial Complex Exterior: It is now possible to get from the right building to the left building. It's an Intermediate Morph Glide with High Jump, and an Advanced without.

##### Main Caves

- Fixed: Drill Excavation: Logic does not expect you to need bombs anymore to break the crystal if Cutscene Skips are enabled.

##### The Tower

- Fixed: Plasma Chamber: It is now logical to escape the room through the left tunnel if the Softlock Prevention option is enabled.

### Cave Story

- Fixed: Cave Story exports with CS:Tweaked now prioritize the mod-specific files over Freeware's. This solves several issues with missing graphics when exporting over a Freeeware game.
- Fixed: Missing graphical assets for rando-exclusive inventory entries in Cave Story: Tweaked exports

#### Logic Database

##### Ruined Egg Corridor

- Added: Health requirements to the Sisters.
- Fixed: Breaking the blocks in `Cthulhu's Abode?` now properly accounts for Super Missile Launcher

### Metroid Dread

- Fixed: DNA placement respects vanilla item placement settings to not assign two items to one location

#### Logic Database

- Added: New trick, Cross Bomb Launch.
- Changed: The Shinesink Clip and Aim Down Clip tricks are now a single Floor Clip trick.

##### Artaria

- Added: Video: Ballsparking into Speed Hallway from the right, charging speed from Energy Recharge Station South.

##### Burenia

- Added: Crossing the gap in Underneath Drogyga with Cross Bomb Launch; Intermediate with Spin Boost, Advanced without.
- Added: Reaching the Missile Tank Pickup in Main Hub Tower Top using Cross Bomb Launch (Advanced).
- Added: Video: Morph Ball Movement Jump in Main Hub Tower Middle.

##### Cataris

- Added: Reaching the Pickup in EMMI Zone Item Tunnel using Cross Bomb Launch (Advanced).
- Changed: The Cross Bomb Skip to reach the Pickup in EMMI Zone Item Tunnel has been reduced from HyperMode to Expert.

##### Dairon

- Added: Getting across the right gap in Early Grapple Room with Cross Bomb.

##### Elun

- Changed: Releasing the X without Bombs or Cross Bombs now requires Knowledge (Beginner).

##### Ferenia

- Changed: Getting across the water in EMMI Zone Exit East with Cross Bombs now additionally requires Cross Bomb Launch (Advanced).
- Changed: Path to Escue: Getting from Door to Save Station Southeast to Dock to EMMI Zone Exit East is now trivial.

##### Ghavoran

- Added: Cross Bomb Launch (Advanced) to get to the Save Station Door in Golzuna Tower from the Missile Tank Pickup.
- Added: Cross Bomb Launch (Beginner) to get the Missile Tank Pickup in Golzuna Tower.
- Added: Video showing the Climb Sloped Tunnels trick to get from the Missile Tank Pickup to the Save Station Door in Golzuna Tower.
- Added: Wall Jump using Spin Boost in Left Entrance.
- Added: Water Space Jump (Intermediate) in Energy Recharge Station, getting up through the Screw Attack Blocks.
- Changed: Using Cross Bomb to get the Missile Tank Pickup in Golzuna Tower now requires Movement (Beginner).
- Changed: The Floor Clip into Golzuna Arena has been reduced from Expert to Intermediate.
- Changed: The Cross Bomb Skip to get across the Pitfall blocks in Cross Bomb Tutorial has been reduced from Expert to Advanced.

### Metroid Prime

#### Logic Database

##### Phendrana Drifts

- Added: Ruined Courtyard: Scan/X-Ray Beginner dash to and from Specimen Storage

##### Tallon Overworld

- Changed: Frigate Crash Site: Overgrown Cavern Climb L-Jump adjusted to Beginner

### Metroid Prime 2: Echoes

- Added: Updated A-Kul's scan with the 2023 CGC Tournament winners.

#### Logic Database

##### Torvus Bog

- Added: The reverse air underwater in Training Chamber now has a method with and without Space Jump (Advanced and Expert respectively). This can be used to get to the bomb slot as well as the door to Fortress Transport Access.

## [7.4.2] - 2024-03-13

This release is identical to 7.4.0 and was released to revert 7.4.1.

## [7.4.1] - 2024-03-13

### AM2R
- Fixed: Hitting Zetas with Charge Beam works again.

### Cave Story
- Fixed: Cave Story exports with CS:Tweaked now prioritize the mod-specific files over Freeware's. This solves several issues with missing graphics when exporting over a Freeeware game.
- Fixed: Missing graphical assets for rando-exclusive inventory entries in Cave Story: Tweaked exports


## [7.4.0] - 2024-03-08

- Added: A warning will be shown when trying to generate a game where more items are in the pool than the maximum amount of items.
- Added: When a game is exported via ftp, a message is displayed indicating that an attempt is being made to connect to the ftp server instead of the patcher's misleading "Done" message.
- Changed: Improved how requirement templates are simplified, improving generation and resolver performance.
- Fixed: Generating a game after customizing a preset will not completely freeze Randovania anymore.
- Fixed: The collection text displayed when mixing Hide All model style with Random models and a cross-game multiworld is now always a generic message when your own pickup is disguised as a pickup of another game.
- Fixed: In the Item Pool tab, selecting Shuffled now works properly for non-progressive entries with multiple copies and certain other items.
- Fixed: Changelog window properly displays images.
- Fixed: Cancelling connecting to the server is better handled now.

### Resolver

- Fixed: Some cases of resolver timeout.

### AM2R
- Added: A popup helping the player to inform how Missile-less Metroid combat works
- Added: The following sprites were added for Dread Multiworld: Energy Tanks, Missile Tanks, Missile Tank+, Power Bomb Launcher, Power Bomb Tank, Varia Suit
- Changed: The following Multiworld sprites were changed in order to fit more with AM2R's art style: Dread's Energy Part, Dread's Wide Beam, Echoes' Amber Translator, Echoes' Cobalt Translator, Echoes' Dark Agon Key, Echoes' Darkburst, Echoes' Dark Torvus Key, Echoes' Emerald Translator, Echoes' Ing Hive Key, Echoes' Sky Temple Key, Echoes' Super Missiles, Echoes' Violet Translator
- Fixed: Rare crash when receiving a flashlight/blindfold in a Multiworld session.
- Fixed: AM2R Speed Booster Upgrades now show properly instead of using the default offworld model.

### Cave Story
- **Major** - Cave Story: Tweaked is now supported as an export platform and included with Randovania.

#### Logic Database

##### Egg Corridor

- Added: Health requirements for the Igor boss fight.

##### Grasstown

- Fixed: Grasstown: Accessing the Jellyfish field from the east side of Chaco's House now properly accounts for weapons/pacifist strats instead of being trivial.
- Added: Health requirements for the Balrog 2 boss fight.
- Added: Health requirements for the Balfrog boss fight.
- Changed: Shelter: Accessing the Save Point and Refill is now logically possible when entering from the teleporter.

##### Mimiga Village

- Added: Health requirements for the Balrog 1 boss fight.

### Metroid Dread

- Added: "Access Permanently Closed" doors can be used in Door Lock Randomizer. This includes new default and alternate textures in cosmetic options.
- Added: New Missile Launcher model for Prime, Echoes, and AM2R multiworld pickups.
- Added: New Super Missile Expansion model for AM2R multiworld pickups.
- Fixed: Wide Beam shields now require the Wide Beam to break, and cannot be cheesed with Wave or Plasma beam.
- Fixed: Saves from a different world in the same multiworld session are correctly handled as incompatible.
- Fixed: Text is patched in all languages, not just English.

#### Logic Database

##### Ghavoran

- Added: In Spin Boost Tower: Expert Speed Booster Conservation from Ledge Below PB Tank to Pickup (PB Tank), as well as a video for this trick.

### Metroid Prime

#### Logic Database

- Added: 35 new Videos to the Database

##### Chozo Ruins

- Changed: Vault: NSJ Bombless Wall Boost lowered to Expert
- Changed: Ruined Nursery: bombless Standable Terrain NSJ lowered to Advanced and w/ SJ lowered to Intermediate
- Changed: Hive Mecha: Fight skip via walkway lowered to Intermediate Movement
- Added: Hive Mecha: Fight skip NSJ Advanced Movement bunny hop
- Added: Furnace: Spider track climb trick description
- Added: Furnace: Bombless Intermediate Movement to West Furnace Access
- Added: Burn Dome Access: Advanced Movement and Wallboost bombless escape
- Added: Hall of the Elders: Advanced Complex Bomb Jump wave slot skip

##### Phazon Mines

- Added: Elite Research: Advanced IUJ scanless climb
- Added: Main Quarry: Advanced BSJ to Waste Disposal
- Added: Metroid Quarantine B: Hypermode Single Room OOB NSJ bombless
- Added: Elevator Access A: Hypermode bombless spiderless climb from Elevator A
- Added: Elevator Access A: Expert Movement logic for climbing without Wave Beam
- Changed: Phazon Processing Center: Item to Maintenance Tunnel L-Jump now has proper X-Ray logic
- Changed: Phazon Processing Center: Item to Maintenance Tunnel Complex Bomb Jump has been properly replaced with Bomb Jump

##### Phendrana Drifts

- Added: Frozen Pike NSJ Bombless Climb from Frost Cave Access now has proper Charge Beam, Scan Visor, and Combat logic
- Added: Hypermode Frozen Pike NSJ Bombless Climb from bottom to top
- Added: Frozen Pike Hypermode BSJ to Transport Access
- Added: Frozen Pike NSJ Hunter Cave to Frost Cave Intermediate Slope Jump
- Changed: Transport Access Single Room OOB lowered to expert and advanced tricks
- Added: Ice Ruins West Courtyard Entryway to middle platform NSJ Hypermode BSJ and NSJ damage boost
- Added: Ice Ruins East Expert Single Room OOB ice item heist
- Added: Ice Ruins East Advanced Single Room OOB and Hypermode Movement spiderless bombless spider track item
- Added: Ruined Courtyard Advanced Movement bunny hop to Save Station A
- Added: New hash words

## [7.3.2] - 2024-02-??

- TODO: fill out or remove.

## [7.3.1] - 2024-02-07

### AM2R

- Fixed: Receiving a suit in a Multiworld session will not place you in the most upper-left position of a room anymore.

## [7.3.0] - 2024-02-07

- Added: Ability to turn off changing "to" Normal Doors in Door Type dock rando.
- Fixed: For Linux and macOS, the auto tracker tooltip will not show black text on black background anymore.
- Fixed: Searching for your own pickup in multiworld sessions will now show only pickups which match *exactly* the name, instead of showing pickups which start with that name.
- Fixed: The import in a multiworld session is blocked if it contains an unsupported game.
- Fixed: Opening the webbrowser for Discord Login doesn't fail on Linux anymore.
- Changed: Scanning ammo in the Prime games will now show nicer text for items that provide negative ammo or multiple positive ammo.
- Fixed: For Windows, the game select tooltip will not render as grey text on grey background in dark mode.
- Added: Games display a banner if they are multiworld compatible.

### Resolver

- Fixed: Some cases of resolver timeout.

### AM2R

- **Major** - Added: Multiworld support for AM2R.
- Added: Auto-Tracker functionality.
- Added: A "Hints"-tab, which describes the hint system used in AM2R in detail.
- Added: A "Hint Item Names"-tab, which describes which names are used to describe the items in offworld hints.
- Changed: Minimal Logic has been adjusted. It now also checks for Morph Ball, Missile Launcher, the DNA and the Baby collection.
- Changed: The Baby now checks for all DNA being collected and will display a message if not.
- Changed: Progressive Suits and Progressive Jumps now display custom sprites instead of Space Jump / Gravity Suit sprites in order to make them more distinct.
- Changed: The yams.json file will not be present anymore for race seeds.
- Fixed: The shell script after exporting works now on Flatpak environments.
- Fixed: Typos in FAQ.

#### Logic Database

- Added: 20 Videos to the Logic Database.

##### Main Caves

- Fixed: In Surface Hi-Jump Challenge: Now correctly uses normal damage instead of lava damage for damage boost.
- Fixed: In Drivel Drive: Intended Ballspark now requires Gravity.
- Changed: In Drivel Drive: Bumped mockball method to Expert.
- Changed: In Western Cave Shaft: Bumped health requirement for the descent to require an Energy Tank in trickless.

##### Golden Temple

- Added: In Guardian Arena: Now accounts for Speed Booster quick kill with Intermediate Knowledge.

##### Hydro Station

- Fixed: In Breeding Grounds Entrance: Activating the EMP Slot now properly accounts for Missiles.

##### Industrial Complex

- Fixed: Renamed the room `Spazer Beam` to `Spazer Beam Chamber`.
- Changed: Upper Factory Gamma Nest: Shinesparking from the room below to get the top item is now an intermediate shinesparking trick.

##### The Tower

- Changed: In Tester Arena, the fight requirements have been restructured with more thorough combat and health requirements.

##### Distribution Center

- Changed: In Dual Gamma Nest, the fight now requires Gravity suit on Trickless Combat. Health requirements adjusted around this change.
- Changed: Distribution Center Exterior West: Shinesparking to get the top Missile Tank is now an intermediate shinesparking trick.
- Changed: Bullet Hell Room Access: Shinesparking to get from `Door to Bullet Hell Room` to `Door to Distribution Facility Intersection` now requires an intermediate shinesparking trick.

### Cave Story

- Fixed: The name for Puppy locations and Labyrinth Shop locations will now be shown correctly on the Location Pool tab.

### Metroid Dread

- Added: Changing the volume of the music, SFX and background ambience is now possible via cosmetic options.
- Changed: Speed Booster Upgrades and Flash Shift Upgrades are now considered minor items instead of major.

#### Logic Database

- Removed: It's no longer logical to push Wide Beam Blocks with Wave Beam without Wide Beam.
- Fixed: All usages of Missiles now require the Missile Launcher.
  - Affects:
    - Fighting Corpius with Normal Missiles.
    - The part of the Z57 fight where you use Storm Missiles to stop the healing.
    - Breaking the Missile Blocks in Dairon - Transport to Artaria.
    - Fighting Escue with Normal Missiles.
    - Fighting Golzuna with Storm Missiles and Normal Missiles.
    - Fighting Central Units.

##### Artaria

- Added: Single Wall Jump (Beginner) to cross the pillar left to right in White EMMI Introduction.
- Added: Using Speed Booster in White EMMI Introduction to get over the pillar left to right, from the BallSpark Hallway Room, also available in Door Lock Rando.
- Fixed: Using Speed Booster in White EMMI Introduction to get over the pillar left to right, from the Teleport to Dairon Room now requires Door Lock Rando to be disabled.

##### Cataris

- Added: The Wide Beam Block in Dairon Transport Access can now be traversed with a Diffusion Abuse trick from below.

##### Ferenia

- Changed: Using Speed Booster to reach the item at the top of Purple EMMI Introduction now requires Speed Booster Conservation (Intermediate).
- Fixed: Energy Recharge Station (Gate): Clearing the Grapple Block from the Upper Bomb Ledge now additionally requires the Main Power Bomb instead of only Power Bomb Ammo.
  - All the other usages of Power Bombs in this area also now require the Main Power Bomb.

##### Ghavoran

- Added: Bomb Jump in Right Entrance, out of the water to the Grapple Block Alcove. Requires Diagonal Bomb Jump and either Out of Water Bomb Jump or Gravity Suit.
- Added: Video showing the Grapple Movement trick in Right Entrance.

### Metroid Prime

- Added: It is now possible to have a seperate total amount and required amount of Artifacts.
- Changed: Minimal Logic now also checks for the Ridley event.
- Fixed: Rare softlock/glitches regarding Central Dynamo maze

### Metroid Prime 2: Echoes

- Added: Having Double Damage no longer causes the morph ball to glow.
- Added: 7 more joke hints.
- Changed: Minimal Logic now also checks for the Emperor Ing event.

#### Logic Database

- Added: 12 videos to the database

##### Torvus Bog

- Added: In Great Bridge: Rolljump method to reach Abandoned Worksite from Temple Access (Top)

## [7.2.0] - 2024-01-05

- **Major** - Added: Rebranded Randovania icons.
- Fixed: Bug where tooltips did not show uncollected item names in the autotracker.
- Changed: Update to the Database Video Directory site to eliminate lag and add modern styling.
- Changed: Autotracker tooltips now display text in black instead of gray.

### Metroid Dread

#### Logic Database

##### Artaria

- Added: In Screw Attack Room: Break the blob with Slide Turnaround Pseudo Wave Beam, requires Gravity Suit. Beginner from the left and Intermediate from the right.
- Fixed: The Advanced Pseudo Wave Beam to break the Blob in Screw Attack Room from the right now handles it not working with Gravity Suit.
- Fixed: Add Slide as a requirement for the Pseudo Wave Beam usages in Melee Tutorial Room and Early Cloak Room.

##### Burenia

- Added: Pseudo Wave Beam to break the bottom right blob in Burenia Hub to Dairon. Requires Slide and Gravity Suit or Diffusion Beam.
- Fixed: When using Power Bomb to break the bottom right blob in Burenia Hub to Dairon, also require the ability to shoot a beam.
- Fixed: Burenia Hub to Dairon: Getting the item in the fan with only Flash Shift now requires at least one Flash Shift Upgrade as well, and also only requires Intermediate movement (instead of Advanced).
- Changed: Main Hub Tower Middle: Climbing out of the water from Left of Central Grapple Block without any items now requires Advanced Movement, up from Intermediate.

##### Ferenia

- Added: In Space Jump Room: Use Grapple Beam to jump out of water above Underwater Ledge Left, and use Single Wall Jump, Spin Boost or Flash Shift to reach Dock to Transport to Ghavoran. Video included.
- Changed: In Space Jump Room: Can traverse from Underwater Ledge Left to Dock to Transport to Ghavoran using Spider Magnet, with either Flash Shift and Wall Jump or Morph Ball and Single Wall Jump.
- Changed: In Space Jump Room: Added a video for reaching the Missile Tank with only Morph Ball and Bombs
- Changed: In Space Jump Room: Added a video traversing from Underwater Bottom to Underwater Ledge Left with only Grapple Beam.

##### Ghavoran

- Fixed: Getting the Energy Part Pickup in Golzuna Tower using Spin Boost and Shinespark Conservation Beginner now correctly requires Morph Ball.
- Changed: Opening the door to Orange Teleportal directly from below, in Golzuna Tower, requires Diffusion Beam.
- Added: The door to Orange Teleportal can be opened from inside the tunnel left after breaking the Speed Booster Blocks, in Golzuna Tower. This requires Charge Beam and either Wave Beam or Pseudo Wave Beam Beginner.

### AM2R

- Added: Research Site Open Hatches as available doors for Door Lock Rando.
- Added: New option to place DNA anywhere.
- Added: New option to force Save Station doors to be normal doors.
- Added: New option to force doors in Genetics Laboratory to be normal doors.
- Added: If the user starts with random items, then an item collection screen will now be shown, telling the player which items they start with.
- Added: Clearer GUI symbols, when expansions have been collected, but not their corresponding launcher.
- Added: When softlock prevention is active, then the first two crumble blocks in Super Missile Chamber will be shoot blocks instead.
- Changed: "Distribution Center - Energy Distribution Emergency Exit" has updated behavior when 'Softlock Prevention' is enabled. Before, only the bottom row of Speed Booster blocks were removed. Now, all of them have been removed, except for the leftmost pillar.
- Fixed: When spinjumping into a progressive Space Jump, the spinjump SFX is not being infinitely looped anymore.
- Fixed: Entering "Hatchling Room Underside" will now show the Metroid scan notification only once.

#### Logic Database

- Added: 15 Videos to the Logic Database.

##### Main Caves

- Added: In Surface Hi-Jump Challenge: Shinespark conservation method to reach item.

##### Hydro Station

- Added: In Inner Alpha Nest South: IBJ method to reach item.
- Changed: In Arachnus Arena: New health and dodging requirements for fighting Arachnus.

##### Industrial Complex

- Added: In Lower Factory Intersection: Can now climb the room by shinesparking after a short charge.
- Added: In Treadmill Room: Going from right to left is now possible via a beginner Shinespark or an intermediate Morph Glide.
- Fixed: In Lower Factory Intersection: Climbing the room now correctly needs a damage boost for wall jumps.
- Fixed: In Shirk Prisons: Going from right to left, now requires Morph Ball, or 4 (Super) Missiles.
- Fixed: In Treadmill Room: Going from right to left via Movement is now impossible.
- Changed: In Torizo Arena: New weapon, health, and dodging requirements for fighting Torizo.

##### Genetics Labratory

- Changed: In Queen Arena: Additional Beam requirements and dodging requirements for fighting Queen trickless.

### Metroid Prime 2: Echoes

#### Logic Database

##### Dark Agon Wastes

- Added: Requirements to trigger the Amorbis fight from below: Spacejump, NSJ Z-Axis Screw Attack or BSJ, and bomb jumps or standable terrain with the energy taken.
- Added: Advanced combat to fight Amorbis after the energy has been taken.
- Changed: Revised Amorbis combat requirements (trickless requires a good weapon + 2 E, beginner requires a weapon and 1 E, intermediate neither)
- Changed: Skipping the Amorbis trigger, or touching it to trigger the fight from below, requires Knowledge set to Intermediate.

### Metroid Prime

#### Logic Database

##### Tallon Overworld

- Added: Advanced Single Room OoB to reach Landing Site item without Morph Ball

## [7.1.1] - 2023-12-26

### Metroid Prime

- Added: A more stream-friendly autotracker layout
- Fixed: Reverted Warrior Shrine -> Monitor Station loading improvement which could sometimes cause crashes
- Fixed: Export compatibility with legacy cutscene skip options
- Fixed: Music issues in Frigate Orpheon, Artifact Temple, Arboretum, Sunchamber Lobby, Burn Dome and Lava Lake
- Fixed: [PAL] Issue with the Artifact Temple teleporter arrival cutscene
- Fixed: Non-NTSC text issues
  - Seed hash not showing on main menu
  - Credits not showing seed spoiler
  - [JP] Font size
- Added: `qolGeneral` improvements
  - Ice wall in Phendrana Shorelines now shatters instead of melting when shot
  - Better Save Station load trigger in Phendrana Shorelines
  - Better door open triggers in Arboretum
- Changed: Back-to-back cutscenes in Artifact Temple now skip as one

### Metroid Prime 2: Echoes

- Added: A more stream-friendly autotracker layout

## [7.1.0] - 2023-12-01

- Fixed: Bug with progressive suits in the autotracker always highlighting first suit
- Changed: "Remove redundant pickup alternatives" and "Stagger placement of pickups" are no longer experimental options and will be included in all presets moving forwards.

### AM2R

- Added: Shell script to make launching randomized games easier on Flatpak.
- Added: Plasma Beam Chamber's crumble blocks will be gone when the softlock prevention setting is turned on.
- Fixed: Visual time of day discrepancy with Septoggs and the tileset if started at GFS Thoth.
- Fixed: A flipped water turbine if the vanilla water turbine was set to be changed to one.
- Fixed: Crash when starting the game and loading a save room which contains a destroyed water turbine.
- Fixed: "Cancel" button not working properly on "Toggle" Missile-Mode.

#### Logic Database

- Changed: Zeta and Omegas combat rebalanced for lower difficulties.

### Metroid Dread

- Added: Power Bomb Limitations now shows up on the Preset Summary when enabled.

#### Logic Database

##### Artaria

- Added: In Screw Attack Room: Get from Door to Freezer(Power) to Start Point 2 by sliding.
- Added: In Screw Attack Room: Get from Start Point 2 to Early SA Platform with Space Jump.
- Added: In Screw Attack Room: Get from Door to Freezer(Power) to Screw Attack Pickup by using Shinespark. Requires Speed Booster Conservation Beginner and Disabled Door Lock Randomizer.
- Added: In EMMI Zone Hub: Get to the item pickup and the top left door from Door to Ballspark Hallway, using Shinespark, Speed Booster Conservation Beginner.
- Added: In EMMI Zone Hub: Get to the item pickup from Door to Ballspark Hallway using Speed Booster and Spider Magnet.
- Fixed: In EMMI Zone Hub: Getting to the item pickup from Door to Ballspark Hallway using Flash Shift and Single Wall Jump is now separated from the Grapple Movement alternative.
- Fixed: In EMMI Zone Hub: Getting to the item pickup from Door to Ballspark Hallway using Flash Shift and Single Wall Jump now requires a Flash Shift Upgrade.
- Fixed: In EMMI Zone Hub: Getting to the item pickup from the lower door to Wide Beam Block Room using a Shinespark now requires Door Lock Rando to be disabled.
- Removed: In EMMI Zone Hub: Redundant option: getting from the lower to the upper Door to EMMI Zone Exit Southwest using Speed Booster when Door Lock Rando is disabled.

##### Burenia

- Added: In Gravity Suit Tower: Getting from the Lower door to Ammo Station South to the Upper door to Gravity Suit Room is in logic with either Power Bombs or after breaking the floor.
- Changed: In Gravity Suit Tower: Getting from the Lower door to Ammo Station South to the Lower door to Gravity Suit Room is now locked behind Highly Dangerous Logic

##### Cataris
- Added: In Underlava Puzzle Room 2: Use Speed Booster with at least one upgrade to shinespark through the speed blocks from the right.

##### Ferenia

- Added: In EMMI Zone Exit Middle: Use Wave Beam and Charge Beam or Power Bombs to open the Upper Door to EMMI Zone Exit West, then traverse through that room to get to the upper door.
- Added: In Purple EMMI Arena: Use Water Space Jump (Intermediate) to jump out of the water to reach the door.
- Changed: In EMMI Zone Exit Middle: Going from the Dock to Map Station to the Door to EMMI ZONE Exit West (Lower) is now trivial.
- Changed: In Purple EMMI Arena: Jumping out of the Water to reach the door using Cross Bombs now requires Water Bomb Jump Beginner. Using Normal Bombs no longer requires Spin Boost.

##### Ghavoran

- Changed: Golzuna logic has been overhauled to include Storm Missiles, Bombs, or Cross Bombs to fight it and forcing Flash Shift, Spin Boost, or Space Jump to dodge its attacks if not using shinesparks to defeat it.
- Fixed: Missing check on PB limitations to get to Orange Teleportal by opening the door from the tunnels below.

### Metroid Prime

- Fixed: Some rooms not appearing on map when "Open map from start" export option is selected
- Fixed: Parasite Queen permadeath when skipping death cutscene
- Fixed: Black bar in Control Tower cutscene
- Fixed: Minor PAL issues regarding Skippable Cutscenes in Exterior Docking Hangar and Sunchamber
- Added: Preset option to force Normal or Hard difficulty in the Main Menu
- Added: More Base QoL
  - All rooms now automatically play music appropriate to the area, even if the original music trigger has not been touched
  - The bomb blocks in Lava Lake and Chapel Tunnel are gone forever once destroyed
  - Fix Arboretum rune scan not always appearing when vines are retracted
  - Fix broken load trigger in Aether Lab Entryway
  - Tweaked the size of some door open and loading triggers
  - Sun Tower Access Ghost can now be seen after performing Early Wild
  - Better music timing of Elite Pirate breakout
  - Fix Chapel of the Elder's item platform not rising up all the way
  - Removed more "flashbang" effects
- Changed: Research Core item acquisition cutscene removed in Competitive Skippable Cutscenes
- Changed: Reintroduce and improve loading trigger optimization in Warrior Shrine
- Changed: Update in-game text when refilling PBs at missile stations
- Changed: The Missile Launcher's broad category is now "missile system" instead of "missile-related upgrade".

#### Logic Database

- Added: Database logic for Hard Mode

##### Chozo Ruins

- Added: Vault NSJ with Wallboosts
- Changed: Decreased Difficulty of Tower of Light NSJ Slope Jump

##### Magmoor Caverns

- Added: Fiery Shores wallcrawl to reach Upper Item

##### Phazon Mines

- Added: Difficult HBJ in MQB Phazon Pit
- Added: Elite Research Single Room OOB to Item
- Added: Upper Elite Research Dash to Reach Item NSJ

##### Phendrana Drifts

- Changed: Thardus Thermaless with Bombs and w/o adjusted
- Added: Phendrana Canyon NSJ Scanless Damage Boost
- Added: Phendrana's Edge NSJ Grappleless BSJ
- Added: Ruined Courtyard NSJ Climb UBJ
- Added: Thardus Skip NSJ from North Quarantine Tunnel

##### Tallon Overworld

- Added: Great Tree Hall Lower NSJ Climb BSJ
- Added: Landing Site B Hop to Reach Gully NSJ

### Metroid Prime 2: Echoes

#### Logic Database

- Changed: Climbing Transport A Access using slope jump + NSJ SA no longer incorrectly requires SJ as well

## [7.0.1] - 2023-11-??

- To be decided if it will be necessary.

## [7.0.0] - 2023-11-03

- **Major** - Added: AM2R has been added with full single player support. Includes Door Lock Rando, some toggleable patches and more.
- Changed: The Changelog window has received a slight overhaul. The date of each release is shown, hyperlinks are fixed, and patch notes are now accessed through a drop-down box (previously used vertical tabs).
- Changed: Trick level sliders ignore mouse scroll inputs, preventing unintended preset changes.
- Changed: The Trick Details list in the menu bar no longer displays tricks that shouldn't be visible in the UI.
- Changed: For Multiworld, sending collected locations to the server can no longer fail if there's an error encoding the inventory.
- Changed: The directory layout has now changed, moving everything that isn't the executable to an `_internal` folder.
- Changed: When verifying the installation, missing files and modified files are listed in the console and log.
- Changed: An explicit error is now displayed when a preset has minimum random starting items higher than the maximum.
- Fixed: Map tracker selects the correct start location if the preset has only one start location that is not the default.
- Fixed: When verifying the installation, the title of the popup now properly says "Verifying installation".
- Fixed: Exporting with hidden item models in a multiworld now works properly.

### Resolver

- Fixed: Bug where damage constraints in chains were not understood correctly.
- Fixed: Damage reductions from multiple suits are no longer multiplied together.
- Improved: The output from the resolver now includes the node with the victory condition.
- Improved: When using verbosity level High or above, the energy is displayed in the output.
- Improved: Speed up resolving of hard seeds by allowing skipping of more kinds of unsatisfied requirements.

### Cave Story

- **Major** - Added: Multiworld support. Currently only supports the version of freeware provided by Randovania.
- Fixed: Exporting Cave Story no longer causes a runtime error.
- Fixed: Presets that start in Camp no longer error in generation.
- Changed: The bookshelf in Prefab House now returns you to Prefab Building, before the boss rush.
- Fixed: Alt-tabbing while in fullscreen no longer crashes the game.
- Fixed: You can no longer select a negative weapon slot from the inventory.
- Fixed: The teleporter menu no longer flickers.

### Metroid Dread

- Fixed: Custom shields now use the correct shader and texture effects and no longer a black background
- Fixed: Issues with negative amount for ammo items. The current amount was set to a wrong value and you had to use a ammo refill station. This also caused issues with the auto tracker and multiworld.

#### Logic Database

- Fixed: The "Power Bomb Limitations" setting is now respected for opening Charge Beam Doors.

##### Artaria

- Changed: Going to Transport to Dairon with Speed Booster now requires the Speed Booster Conservation trick set to Beginner.
- Changed: The item above Proto EMMI now requires Speed Booster Conservation set to Beginner when reaching it with Speed from the top.
- Changed: Using Speed Booster to reach the pickup in EMMI Zone First Entrance now requires either the EMMI defeated or Speed Booster Conservation set to Beginner.

##### Burenia

- Added: Use Spin Boost with Wall Jump to climb from left to right at the top of Gravity Suit Tower.
- Changed: The Early Gravity sequence now requires the Speed Booster Conservation trick set to Beginner.

##### Cataris

- Added: Ledge warp out of the Diffusion Beam Room to avoid being trapped by the one way door and the blob.
- Changed: The item in Dairon Transport Access now requires the Speed Booster Conservation trick set to Beginner.
- Changed: The speed blocks leading to Underlava Puzzle Room 2 now require the Speed Booster Conservation trick set to Beginner or Power Bombs.

##### Dairon

- Changed: The lower item in the Freezer now requires the Speed Booster Conservation trick set to Beginner.
- Changed: The item in Ghavoran Transport Access now requires the Speed Booster Conservation trick set to Beginner when using Space Jump.
- Changed: The item in Storm Missile Gate Room now requires the Speed Booster Conservation trick set to Beginner when coming from above.

##### Elun

- Added: Elun's Save Station is now a valid starting room.
- Changed: The item in Fan Room now requires the Speed Booster Conservation trick set to Beginner.

##### Ferenia

- Added: Emmi Zone West Exit now has a Damage Boost trick to move from the center platform to the west door.
- Changed: The item in Fan Room now requires the Speed Booster Conservation trick set to Beginner or Gravity Suit with door lock rando disabled.
- Changed: The item in Speedboost Slopes Maze now requires the Speed Booster Conservation trick set to Beginner.
- Changed: The Missile+ Tank in Space Jump Room now requires the Speed Booster Conservation trick set to Beginner.

##### Ghavoran

- Changed: Going up Right Entrance with Speed Booster now requires the Speed Booster Conservation trick set to Beginner.
- Changed: The upper item in Golzuna Tower now requires the Speed Booster Conservation trick set to Beginner when using Spin Boost from the top.

### Metroid Prime

- Changed: In the Auto-Tracker Pixel Theme, visors are now pilled, Boost Ball icon with a proper trail, improvements to Power Bomb icon.
- Fixed: Counting normal damage reductions from suits twice.
- Fixed: Item position randomizer not being random.
- Fixed: Foreign object in ruined shrine
- Fixed: Room rando + cutscene skip compatibility
- Fixed: Crash when exporting a seed with a blast shield in phazon infusion chamber and essence death teleporter
- Fixed: [PAL/JP] Restored Missile and Charge shot stun in one hit on Ridley
- Fixed: [PAL/JP] Restored Wavebuster cheese on Ridley
- Fixed: When customizing cosmetic options, the labels are now properly updated.

### Metroid Prime 2: Echoes

- Added: One new Joke Hint referring to Raven Beak added to the pool
- Changed: In the Auto-Tracker Pixel Theme, visors are now pilled, Boost Ball icon with a proper trail, Screw Attack icon now faces clockwise, dedicated Power Beam icon.
- Changed: Damage Requirements for Warrior's Walk Item Pickup has been lowered from 80 to 60 dmg in total (30 energy getting the item and 30 energy going back)

## [6.4.1] - 2023-10-12

### Metroid Dread

- Removed: The "Power Bomb Limitations" has been disabled due to issues. This will be re-added in the future.

## [6.4.0] - 2023-10-05

### Metroid Dread

- Fixed: The "Power Bomb Limitations" setting is now accounted for by logic.

### Metroid Prime:

- Fixed: When room rando is enabled, cutscenes are no longer skippable to avoid a bug with elevators. This will be properly fixed in the future.

## [6.3.0] - 2023-10-02

- Added: During generation, if no alternatives have a non-zero weight, try weighting by how many additional Nodes are reachable.
- Added: Data Visualizer now has a very visible checkbox to quickly toggle if the selected trick filters are enabled.
- Added: When trick filters are enabled, a line is added indicating how many requirements are being filtered.
- Changed: The generator will now consider placing Energy Tanks, if there's a damage requirement that's exactly high enough to kill the player.
- Fixed: The menu option for viewing all Randovania dependencies and their licenses has been restored.
- Fixed: The generator should now handle cases with negative requirements a little better.
- Fixed: Map tracker works again for Metroid Dread and Metroid Prime.

### Resolver

- Fixed: Bug where nested requirements were combined wrongly.
- Improved: Order of exploring certain dangerous events.

### Metroid Dread

- Added: Enky and Charge Beam Doors can be made immune to Power Bombs. This is enabled in the Starter Preset, and can be toggled in Preset -> Game Modifications -> Other -> Miscellaneous -> Power Bomb Limitations.
- Added: Warning in the FAQ about custom text not displaying if the game is played in languages other than English.
- Changed: Exporting games is now significantly faster.

#### Logic Database

- Added: 3 videos to the logic the database for a diagonal bomb jump in Ghavoran, a single-wall jump in Cataris, and a diffusion abuse trick in Artaria.

##### Artaria

- Changed: EMMI Zone Spinner: The connection to the pickup that is available before flipping the spinner now also requires door lock rando and Highly Dangerous Logic to be enabled.

##### Burenia

- Changed: Teleport to Ferenia: Using Speed Booster to get past the Shutter Gate now requires Speed Booster Conservation Beginner.

##### Cataris

- Changed: Thermal Device Room South: The connections to the thermal door that closes after using the thermal device now logically remains open when door lock rando is disabled and the "Can Slide" and "Shoot Beam" templates are satisfied. This is a handwave that makes the thermal device no longer a dangerous resource.
- Changed: Single-wall Jump trick in Cataris Teleport to Artaria (Blue) now requires a slide jump.
- Changed: Exclude Door above First Thermal Device from Door Randomization. Effectively making the First Thermal Device a safe action also when doors are randomized.

##### Dairon

- Changed: Yellow EMMI Introduction: Using Speed Booster to go through the Shutter Gate, right to left, no longer requires Flash Shift Skip.

##### Ferenia

- Changed: Purple EMMI Introduction: Using Speed Booster to get past the Shutter Gate now requires Speed Booster Conservation Intermediate instead of Flash Shift Skip Beginner.

##### Ghavoran

- Changed: The connection of EMMI Zone Exit Southeast and EMMI Zone Exit West is now a proper door. This enables it to now be shuffled in door lock rando.
- Changed: Going backwards through the Eyedoor now requires having first destroyed it, Flash Shift and Intermediate Movement, or being able to tank the damage.

### Metroid Prime

- Fixed: Door from Quarantine Access A to Central Dynamo being inoperable with Reverse Lower Mines enabled.
- Fixed: Minor issues with new skippable cutscenes option.
- Fixed: PAL export with skippable cutscenes
- Fixed: Flaahgra crash with skippable cutscenes (fingers crossed)
- Fixed: Warrior shrine loading behavior
- Changed: Remove white screen flash effect when crates explode.
- Changed: Skippable cutscene modes are no longer experimental. Skippable is the new default. Competitive cutscene mode has been updated appropriately.
- Changed: Update tournament winner scan in Artifact Temple
- Changed: Improve loading times when leaving MQB
- Changed: Parasite Queen no longer respawns on 2nd pass
- Changed: The post-Parasite Queen layer in Biotech Research Area 1 now prevents backtracking through Emergency Evacuation Area (1-way door)
- Removed: Major/Minor Cutscene Mode (Major hidden behind experimental options)

#### Logic Database

##### Impact Crater

- Added: The Metroid Prime Exoskeleton fight has full combat logic.

##### Chozo Ruins

- Added: Sun Tower Sessamoharu Complex Bomb Jump to Skip Super Missiles/Scan Visor

##### Phazon Mines

- Added: Phazon Processing Center between Pickup and Maintenance Tunnel Door
- Fixed: Traversing from the Spider Track Bridge to the Quarantine Access A door in Metroid Quarantine A now properly requires the barrier to be removed or `Backwards Lower Mines` to be enabled.

##### Phendrana Drifts

- Added: New Thardus Skip Method from Room Center
- Added: Quarantine Monitor to North Quarantine Tunnel Thardus Skip
- Added: Phendrana Shorelines Spider Track item without spider ball out of bounds trick

### Metroid Prime 2: Echoes

- Changed: When Progressive Grapple is enabled, it will now show `2 shuffled copies` rather than `Shuffled` for better consistency.
- Changed: A proper error message is displayed when mono is not found, when exporting a game on macOS and Linux.

#### Logic Database

- Added: 22 videos to the logic database. see the [Video Directory]
(https://randovania.github.io/Metroid%20Prime%202%20Echoes/) for the full collection
- Added: Comments to some Beginner Bomb Jump tricks
- Changed: The trick setting "Suitless Ingclaw/Ingstorm" got renamed to "Suitless Dark Aether" with the intention to cover more tight Dark Aether energy requirements outside of Ingclaw or Ingstorm related checks.

##### Sky Temple Grounds:

- Changed: War Ritual Grounds, Shrine Access, Lake Access, Accursed Lake, Phazon Pit and Phazon Grounds will now require a Suit on trickless settings

##### Agon Wastes:

- Added: Main Reactor: Scan Dash (Advanced) to reach the Luminoth Corpse which allows to reach the item through Slope Jumps and Standable Terrain (Advanced).
- Added: Main Reactor: It is now possible to get to the item with only Spider Ball, Morph Ball Bombs, Standable Terrain (Intermediate) and Bomb Space Jump (Expert) without Space Jump.

##### Dark Agon Wastes:

- Added: Hall of Stairs: Bomb Space Jump (Advanced) to reach Save Station 3 Door without Space Jump

##### Dark Torvus Bog:

- Added: Portal Chamber (Dark): It is now possible to reach the Portal with a Slope Jump (Intermediate) and Screw Attack without Space Jump.

##### Sanctuary Fortress:

- Added: Main Gyro Chamber: Instant Morph (Hypermode) into boost, to destroy the glass to Checkpoint Station
- Added: Reactor Core Item pickup now possible with just Spider Ball and Morph Ball Bombs via Standable Terrain (Intermediate) and Bomb Jump (Intermediate)
- Added: Vault: Extended Dash (Expert) and Boost Jump (Expert) Method to reach the Spinner Side
- Added: Accessing the portal in Watch Station with a Bomb Space Jump (Advanced) to reach the Spider Track, Standable Terrain (Advanced) to reach the Bomb Slot, and an Instant Morph (Advanced)

##### Ing Hive:

- Added: Hive Temple Access: Slope Jump (Expert) into Screw Attack to skip Hive Temple Key Gate
- Changed: Temple Security Access: Z-Axis Screw Attack Trick is changed into Screw Attack into Tunnels (Advanced)
- Changed: Culling Chamber and Hazing Cliff will now require a Suit on trickless settings

## [6.2.0] - 2023-09-02

- Added: "Help -> Verify Installation" menu option, to verify that your Randovania installation is correct. This is only present on Windows.
- Changed: Game generation is now up to 150% faster.
- Changed: The resolver now tries otherwise safe actions behind a point of no return before it tries actions that give dangerous resources. This makes the solve faster by avoiding some cases of backtracking.
- Changed: Comments no longer prevent And/Or requirements from being displayed as short form.
- Fixed: Auto Tracker icons that were supposed to be always visible no longer show as disabled.
- Fixed: Opening race rdvgame files from older Randovania versions now works properly.
- Fixed: Exporting games with hidden Nothing models don't crash during the exporting process anymore.
- Fixed: For macOS, exporting Metroid Prime 2: Echoes games does not require you to run Randovania from within a terminal anymore to see the Mono installation.

### Metroid Dread

- **Major** - Added: Elevator and Shuttle randomizer. The destination is shown on the elevator/shuttle's minimap icon and in the room name, if enabled. This will show different area names to the logic database for some items.
- **Major** - Added: Split beams and missiles. When playing with non-progressive beams or missiles, each individual upgrade provides a unique effect instead of providing the effects of all previous upgrades.
- Added: An in-game icon will appear if the player becomes disconnected from the multiworld server.
- Changed: The Starter Preset and April Fools 2023 preset now have non-progressive beams and missiles, instead of progressive.
- Changed: Bomb Shields are no longer vulnerable to Cross Bombs.
- Fixed: The door model for certain door types now uses the intended textures correctly.
- Fixed: The save file percentage counter and the per-region percentage counter are now all updated correctly.

#### Logic Database

- Added: Diagonal Bomb Jump in Ferenia - Speedboost Slopes Maze.
- Added: Diagonal Bomb Jump in Burenia - Main Hub Tower Top, to the Missile Tank, using either Gravity Suit or an out of water bomb jump.
- Added: In Dairon - West Transport to Ferenia, use Wave Beam to push the Wide Beam Block from above, without Wide Beam.
- Added: Logic to handle having Ice Missiles without Super Missile.
- Added: In Ghavoran - Teleport to Burenia, Cross Bomb Skip using just Morph Ball to get to and from the Pickup. Rated one level higher than the corresponding usage with Flash Shift or Spin Boost.
- Added: Ledge Warp usage to flip the spinner in Ghavoran next the Transport to Elun, and in Elun to release the X.
- Added: All Chozo-X encounters now have energy requirements.
- Changed: Added Wide Beam to missile farming during Kraid's fight.
- Changed: Fighting Kraid in Phase 2 without going up is moved from Beginner Combat to Intermediate.
- Changed: Fighting Kraid with no energy is now Intermediate Combat. Fighting with 1 Energy Tank is Beginner.
- Changed: Dodging in all Chozo-X fights now has Flash Shift as trivial, Spin Boost with Beginner Combat, and nothing with Intermediate.
- Changed: In Dairon - Teleport to Artaria, breaking the speed blocks is no longer "dangerous". This is done by removing the "Before Event" condition on breaking the blocks from above.
- Changed: In Artaria - Water Reservoir, breaking the blob is no longer "dangerous", as long as Slide is not randomized. This was previously dangerous because there's a connection in EMMI Zone Exit Southwest that makes use of Speed Booster, however, by simply adding a "Can Slide" option on the same condition, the logic now sees the blob as safe.
- Changed: In Burenia: Fighting Drogyga is now only "dangerous" if Highly Dangerous Logic is enabled. This is achieved by adding a Highly Dangerous Logic constraint on all instances where the logic uses "Before Drogyga" on connections in the Underneath Drogyga room.
- Changed: Move victory condition to after Raven Beak, and encode all requirements to finish the escape sequence to that connection. This avoids having a "dangerous" resource at the end of the game.
- Changed: In Burenia - Main Hub Tower Middle, lowering the Spider Magnet Wall is now "dangerous" only when Highly Dangerous Logic is enabled. The connection from the bottom of the room to the Pickup Platform that uses Grapple Movement requires the Spider Magnet Wall to not be lowered now requires Highly Dangerous Logic. The randomizer currently doesn't have the necessary options to make this connection mandatory in any seeds anyway.
- Changed: Most instances of pushing Wide Beam Blocks by using Wave Beam through walls now no longer need Wide Beam. Notable exception is Dairon - West Transport to Ferenia, from below.
- Changed: Boss fight logic using Ice Missile without Super Missile is no longer an option, and effectively requires as many missiles as with normal Missiles.
- Changed: Boss fight logic now understands how damage values work with Split Beams behavior.
  - Affected bosses: Robot Chozo fights, Chozo X fights and Raven Beak.
  - Having only Plasma Beam or only Wave Beam is only used to fight the Robot Chozos, at Combat Intermediate.
  - Having both Plasma Beam and Wave Beam is considered as the same bracket as only Wide Beam.
  - Having Wide Beam and Wave Beam is considered as the same bracket as Wide Beam and Plasma Beam.
- Changed: Exclude Ghavoran door between Flipper Room and Elun Transport Access from being shuffled as a Grapple Beam door in Door Lock rando. This is to enable a Ledge Warp to flip the Spinner from below.
- Changed: In Ghavoran - Flipper Room, rotating the flipper the normal way can now be in logic before having pulled the Grapple Block at Right Entrance or having turned on Power Switch 2 in Dairon, if Transport Randomizer is enabled.
- Changed: Revised logic for fighting Corpius
  - When using missiles without an ammo requirement, the X must not have been released.
  - Using Cross Bomb is moved to Combat Beginner
  - For Missiles, Super Missiles and Ice Missiles, the number of required missiles is reduced by 1, which matches the pre-existing comments. These alternatives remain Combat Intermediate.
  - For Missiles, Super Missiles and Ice Missiles, these can now also be used without combat tricks, but you need 1.5x as many units of Missiles ammo as the combat trick version.
  - Added Storm Missiles.
- Fixed: A typo in the room name Ferenia - East Transport to Dairon has been changed from East Transport to Darion.
- Fixed: In Burenia - Teleport to Ghavoran, to open the Plasma Beam door from below, add requirement to have Plasma Beam. This becomes relevant with Separate Beam Behavior.
- Fixed: In Artaria - Teleport to Dairon, to enter the teleport itself using Wave Beam, add requirements to have Wide Beam and Door Lock Rando being disabled. The former becomes relevant with Separate Beam Behavior.
- Fixed: In Cataris - Kraid Area, when using Wave Beam to fight Kraid from behind, you now also need the rest of the rest of the requirements to fight Kraid.

### Metroid Prime

- Fixed: One-way elevator mode not able to generate
- Fixed: Doors openable underneath blast shields
- Fixed: Doors and Blast shields hurting the player with reflected shots
- Fixed: Starting items getting  ignored when starting in Connection Elevator to Deck Alpha
- Fixed: Skipping the cutscene in Connection Elevator to Deck Alpha also skips item loss
- Fixed: Doors in Omega Research not locking
- Fixed: Elite Control entry Barrier activating again
- Fixed: Hall of the Elders "New Path Opened" HUD Memo not appearing
- Fixed: Some unskippable cutscenes
- Fixed: Removed HUD Memos in Emergency Evacuation Area
- Fixed: Timing of Metroids in Metroid Quarantine A
- Fixed: Stuck camera in control tower
- Fixed: Timing of flying pirates in control tower
- Fixed: Echoes Unlimited Missiles model now appears larger
- Added: More Quality of life improvements over vanilla
  - Colorblind friendlier flamethrower model
  - Power Bombs now have a heat signature
  - Power Conduits activate even if only 1 of 3 wave particles hit
  - Main Quarry power conduit no longer reflects charged wave
  - Added lock to top door during Phazon Elite fight
  - Doors unlock from picking up the artifact item instead of the Phazon Elite dying

#### Logic Database

##### Chozo Ruins

- Added: Reverse Flaahgra in Sun Tower is now logical
- Added: Furnace E Tank Wall Boost Escape
- Added: Transport Access North Wallboost to Hive Totem from Elevator
- Added: Trigger Ghosts from Sun Tower Access without Bombs or Spider

##### Phazon Mines

- Added: Fungal Hall A now has Energy and Combat Logic
- Added: Fungal Hall A SJ Scan Dash Grapple Skip
- Added: Fungal Hall Access NSJ Bombless Escape to Fungal Hall A

##### Phendrana Drifts

- Changed: Phendrana Canyon Pickup NSJ Bombless Triple Boost Adjustments
- Changed: Control Tower Plasma Skip is now Beginner
- Added: Hunter Cave Bunny Hop to reach Hunter Cave Access from Lower Edge Tunnel
- Added: Hunter Cave Slope Jump to reach Chamber Access from Lake Tunnel

##### Tallon Overworld

- Added: Root Cave Climb NSJ Boost Strat

### Metroid Prime 2: Echoes

- Added: New cosmetic suit options. Please note that these suits require the experimental patcher to be enabled.
- Added: The internal game copy is automatically deleted when exporting a game fails in certain situations.

#### Logic Database

- Added: 307 videos to the logic database. see the [Video Directory]
(https://randovania.github.io/Metroid%20Prime%202%20Echoes/) for the full collection.

##### Temple Grounds

- Added:  NSJ Extended Dash (Expert) to cross Grand Windchamber through the middle platform.

##### Sky Temple Ground

- Removed: Phazon Grounds NSJ, No SA -> Invisibil Objects (Hypermode) or Movement (Expert) and Dark Visor. Doesn't exist.

##### Agon Wastes

- Added: NSJ Extended Dash (Advanced) to reach Temple Access Door in Mining Station A.

##### Sanctuary Fortress

- Added: Extended Dash (Expert) to reach the Scan Post in Watch Station Access from Main Gyro Chamber Door.
- Added: Extended Dash (Expert) to reach Main Gyro Chamber Door in Watch Station Access from the Scan Post Side.
- Added: Workers Path - Screw Attack from Z-Axis (Intermediate) now requires Bomb Space Jump (Intermediate) from Dynamo Works
- Added: Workers Path - Bomb Jump (Advanced) method added to reach cannon NSJ from landing platform

## [6.1.1] - 2023-08-07


- Changed: Improve performance significantly when opening a Multiworld session with long history.
- Changed: Slightly improve performance when opening game details.
- Fixed: The correct error is displayed when the incorrect password is provided for Multiworld Sessions.

### Metroid Dread

- Fixed: The progress bar when exporting no longer reaches 100% earlier than intended in some situations.
- Added: Racetime seeds can now be directly imported into Randovania

## [6.1.0] - 2023-08-02

- **Major** - Removed: Starting sessions is no longer necessary and has been removed as an option. It's now always possible to clear a generated game.
- Added: Importing permalinks and rdvgames in a multiworld session now creates new worlds if missing.
- Added: The Generation Order spoiler now has a field to filter it.
- Added: An "Export Game" button has been added to "Session and Connectivity" tab as a shortcut to export any of your worlds.
- Added: It's now possible to filter the history tab in a Multiworld session.
- Added: Add Ready checkbox for Multiworld sessions.
- Added: A new tool was added to the Pickup tab of Game Details that lets you quickly find in which worlds your pickups are.
- Added: The time a world last had any activity is now displayed in the Multiworld session.
- Added: A toggle for allowing anyone to claim worlds in a Multiworld session.
- Added: Sending pickups to an offline world now updates the auto tracker.
- Added: Warnings now show up in Multiworld sessions if you're not connected to any of your worlds.
- Changed: The popup when replacing a preset for a Multiworld Session now has the same features as the solo game interface.
- Changed: Text prompts now default to accepting when pressing enter.
- Changed: Reorganized the top menu bar. The Advanced menu is now called Preferences, with an Advanced sub-menu. Opening the Login window is now in the Open menu.
- Changed: The handling for presets that can't be loaded have been improved.
- Changed: Finishing a session is now called hiding a session, and now can be undone.
- Fixed: Multiworld now properly respects major/minor configuration of each world.
- Fixed: The generation order for multiworld session now correctly handles any kind of names.
- Fixed: Any buttons for changing presets or deleting worlds are properly disabled when a game is being generated.
- Fixed: Import rdvgames for games that uses certain features, like Sky Temple Keys on Bosses or Metroid DNA in Dread, now works properly.
- Fixed: Session Browser now properly sorts by creation date and user count. It also now properly defaults to showing recent sessions first.
- Fixed: Tracking another user's inventory now properly keeps working after a connection loss.
- Fixed: Sorting the session history and audit log now works properly.
- Fixed: In Multiworld session, the Claim world button is now properly disabled when you don't have permissions.
- Fixed: Changing a preset no longer causes it to lose its position in the tree.
- Removed: Connecting to Dolphin on Linux executable builds is now hidden on known situations that it doesn't work properly.

### Metroid Dread

- **Major** - Added: Multiworld support for Dread.
- Changed: Ryujinx (Legacy) is disabled when auto-tracker support is on, or in a multiworld.
- Fixed: Dairon - Navigation Station North can no longer be assigned a hint, which would then be replaced with DNA Hints.
- Added: A new auto-tracker layout featuring progressive items.
- Added: Custom shields now have alternate and more accessible models, which can be toggled per-shield in Cosmetic Options.

#### Logic Database

- Added: 2 videos to the database
- Added: Slide from right to left in Cataris - Total Recharge Station South.
- Added: Grapple Movement to get from Lower Door to Wide Beam Block Room to Upper Door in Artaria - EMMI Zone Hub.
- Added: Crossing the water gap in Ferenia EMMI Zone Exit East with just Bombs (Hypermode IBJ and DBJ) or Cross Bombs and a Slide Bomb Boost (currently Movement Advanced).
- Added: Use Speed Booster and Gravity Suit to escape Cataris - Kraid Arena after fighting Kraid.
- Added: Using Wall Jump to get past the Flash Shift gate in Burenia - Teleport to Ferenia.
- Changed: Make it possible to get to the Diffusion Beam location without Morph Ball.
- Fixed: Entering Hanubia Orange EMMI Introduction from the right now requires having beaten the Red Chozo.
- Fixed: The Pseudo Wave Beam in Burenia - Burenia Hub to Dairon now correctly requires Wide Beam.
- Fixed: Logic issues surrounding ending the Chain Reaction sequence in Artaria, aka the Vanilla Varia Suit area.
- Removed: In Cataris - Green EMMI Introduction, the advanced Pseudo Wave Beam to break the blob from below is removed.
- Removed: In Ghavoran - Blue EMMI Introduction, the trickless Ballspark to climb the room has been removed.

### Metroid Prime

- Added: Experimental Option - `Skippable` Cutscene Mode. Keeps all cutscenes in the game but makes it so they can be skipped with the START button
- Added: Experimental Option - `Competitive (Experimental)` Cutscene Mode Removes some cutscenes from the game which hinder the flow of competitive play. All others are skippable. This will eventually replace the existing Competitive implementation.
- Added: Introduction of non-critical fixes and improvements to the base game such as fixed sound effects and removed tutorial popups. Those wanting an untainted experience of the vanilla game may still do so at their own risk by activating "Legacy Mode". For technical description of what's changed, see [qol.jsonc](https://github.com/toasterparty/randomprime/blob/randovania/generated/json_data/qol.jsonc)
- Added: Completely overhauled how custom Blast Shields and Doors look
- Added: Morph Ball Bomb and Charge Beam door locks now use Blast Shields so that they only need to be opened once with that weapon
- Added: New "Gamecube" pickup model which acts as a placeholder for all non-nothing items without a suitable model which can be displayed natively
- Added: The "Hints" page in the "Game" window now lists the location of the Phazon Suit hint.
- Changed: Non-NTSC enemies now have their health reset to match NTSC 0-00
- Changed: Blast Shields are much more visible in dark rooms
- Fixed: Random Elevators settings should no longer have mismatches between the UI and the preset regarding which elevators are excluded.
- Fixed: HoTE statue door can now handle a blast shield cover
- Fixed: Old scan points lingering in Door Lock Rando
- Fixed: Door Lock Rando shields now make explosion sounds

#### Logic Database

- Added: 52 videos to logic database, bringing the total available via the [Video Directory](https://randovania.github.io/Metroid%20Prime/) to 276

##### Chozo Ruins

- Added: The Hall of the Elders Ghost Skip from Reflecting Pool Access to reach Crossway Access South, using advanced level tricks.
- Added: Knowledge (Intermediate) for reaching Elder Chamber without fighting the Chozo Ghost.
- Added: Main Plaza - Tree item OoB logic.
- Added: Crossway - Easier boost only method for item.
- Changed: Tower of Light - Reduced gravityless SJ slope jump to tower chamber to Beginner.
- Fixed: Ice Beam has been removed from the connection to Elder Chamber in Hall of the Elders.
- Fixed: The Door in Tower of Light Access that leads to Ruined Shrine is now a normal Door instead of a Wave Beam Door.
- Changed: Ruined Nursery Bombless Standables Logic Adjustments
- Added: Ruined Nursery Bombless w/ Boost strat
- Added: Training Chamber Ghost Skip

##### Phendrana Drifts

- Changed: Quarantine Cave - Various cleanup with Thardus fight logic. Reworked visor requirements. Added Missile strategy (allows Ice Beam only fight logically).
- Added: Added Quarantine Cave NSJ Scan Dash to Q-Mon Tunnel
- Added: Dash to Q Mon from Room Center with SJ
- Added: Reverse Thardus Skip Logic (Scan and Scanless)
- Added: Thardus Hop
- Changed: Ice Ruins West Baby Sheegoth Jump Damage Requirements and Trick Adjustments
- Added: Gravity Chamber Pickup (Missile) NSJ w/o Grapple/Plasma Dash Method and Bombu Method

##### Phazon Mines

- Added: Metroid Hop to reach Missile from Quarantine Access A
- Changed: Various Metroid Quarantine A logic adjustments
- Fixed: NSJ Phazon Processing Center having too few requirements

### Metroid Prime 2: Echoes

- Added: Tracker layout "Debug Info", which also shows details useful for investigating errors.
- Added: The Coin Chest model from multiplayer is now used for offworld items instead of the ETM model.
- Changed: The Power Beam and the Morph Ball now use the Coin Chest model when shuffled, instead of the ETM model.
- Added: 4 new joke hints in the pool.
- Fixed: The gate in Command Center now opens correctly when using the new patcher.
- Fixed: Doors in Venomous Pond can no longer become blast shields.
- Fixed: The door from Sacrificial Chamber Tunnel to Sacrificial Chamber has been excluded from door lock rando.
- Fixed: Random Elevators settings should no longer have mismatches between the UI and the preset regarding which elevators are excluded.

#### Logic Database

- Added: 4 videos to logic database, see the [Video Directory](https://randovania.github.io/Metroid%20Prime%202%20Echoes/) for the full collection

## [6.0.1] - 2023-07-04

- Added: Option for disabling crash reporting and monitoring.
- Added: In multiworld sessions, you're prevented from selecting a preset that is incompatible with multiworld.
- Added: In multiworld sessions, world names must now be unique.
- Changed: The Privacy Policy has been updated to mention crash reporting and monitoring.
- Changed: Tweaked the error reporting for generating and exporting games.
- Fixed: Importing permalinks and spoilers in multiworld no longer fails.
- Fixed: Generation order is no longer hidden when Door Lock is enabled with Types mode.
- Fixed: Pickups providing negative resources can now be sent in multiworld games.
- Fixed: The prompt for a session name no longer deletes spaces at the end, making it easier to split words.
- Fixed: In multiworld sessions, the copy permalink button is properly disabled before a game is available.

## [6.0.0] - 2023-07-03

- **Major** - Multiworld support has been significantly changed! New features include:
  *  Sessions now have Worlds instead of rows with users, and users can be associated with any number of Worlds.
     * This means it's now possible to play a Multiworld entirely solo.
  *  You can connect to one Dolphin and any number of Nintendont at the same time.
  *  Multiple sessions can be opened at the same time.
  *  A session window is no longer required to be kept open. As long as Randovania is connected to a game, the server communication works.
- Added: It's now possible to drag presets directly into the root of the presets.
- Added: The order you place presets when drag and dropping is now saved.
- Added: New command line arguments `--local-data` and `--user-data` to allow configuring where Randovania saves its data.
- Added: New Door Lock rando mode - Types. In this mode, every single door of a type is swapped with another type. Generation times should be fast and be compatible with multiworld.
- Added: Interface to customize preset description.
- Added: It's now possible to save rdvgame files for race games. This is not available for multiworld.
- Added: When editing a Pickup Node, there's now a button to find an unused pickup index.
- Added: When viewing the spoiler log in a Multiworld session, it will now display the names for each world rather than "Player 1", "Player 2", etc.
- Changed: Discord login is now performed via your browser, instead of the Discord client.
- Changed: Door Lock mode Two-way is now named Doors. The functionality is unchanged.
- Changed: Improved preset descriptions, making them significantly simpler.
- Changed: Some preset options which are not ready for wide consumption have been hidden by default. To show all preset options, please select `Advanced > Show Experimental Settings`.
- Changed: In the Data Visualizer, requirements are now displayed using a tree widget, which allows for collapsing the and/or blocks.
- Changed: Optimized the solver by allowing more resources as additional resources, allowing more actions to be skipped until the necessary resources are found.
- Changed: For Multiworld, it's now preferred to have an additional pickups than placing it in another player's game, when there's no locations left in your game.
- Changed: Randovania now internally uses the term `Region` for what used to be called a `World`. This is mostly an internal change.
- Changed: Connecting to Dolphin is now hidden on macOS, as it never was supported.
- Changed: Door Lock rando generation is now up to 50% faster.
- Fixed: Issue where the resolver didn't find the paths that lead to taking the least damage.
- Fixed: The resolver no longer allows events as additional requirements. This fixes a problem that could lead to an event locking itself.
- Fixed: The `database render-region-graph` command now works properly.

### Cave Story

- Nothing.

### Metroid Dread

- **Major** - Added: Random Starting Locations is now supported. This enables all Save Stations, Navigation Stations, and Map Stations as possible starting options.
- Added: New cosmetic option to display Randovania's area names on the HUD, either always or after room transitions.
- Added: Door Lock Randomizer can randomize doors to be weak to Ice Missile, Storm Missile, Diffusion Beam, Bombs, Cross Bombs, Power Bombs.
- Added: New option under "Game Modifications" to choose how inconsistencies in Raven Beak's damage resistance are handled.
- Added: Auto tracker is now supported via a new game connection choice.
- Added: Exporting now checks if the RomFS folder has some required files.
- Changed: The doors in Itorash are now excluded from being shuffled in Door Lock Randomizer.

#### Patcher Changes

- Added: Belated April Fools 2023 preset. Enables door rando by default, as well as some surprise changes to the item pool. Make sure to see what advice ADAM has to give!
- Changed: Pickups can be configured to take away some of an item instead of giving more (e.g. missile tanks could take away missiles when collected).
- Fixed: Using Morph Ball in Proto Emmi sequence no longer crashes the game.

#### Logic Database

- Added: Grapple Movement (Beginner) for going up the left side of Burenia - Main Hub Tower Middle.
- Added: Movement (Intermediate) and Water Bomb Jump (Intermediate) for getting out of the water at the same spot.
- Added: Grapple Movement (Beginner) for the Grapple only method of reaching the Missile Tank in Main Hub Tower Top.
- Added: Use Speed Booster to skip breaking the blob submerged in water in Artaria Early Cloak room, requires Speed Booster Conservation (Beginner).
- Added: Use Flash Shift to go right after getting the pickup in Artaria EMMI Zone Spinner.
- Added: Use Flash Shift and Slide Jump to go from Artaria White EMMMI Arena to the top door to EMMI Zone Spinner.
- Added: A new way to reach the tunnel in EMMI Hub Zone with Spider Magnet, Flash Shift and Single-wall Wall Jump (Advanced).
- Added: Use a Shinespark to climb up from Above Screw Attack Blocks in Burenia Main Hub Tower Bottom with only Gravity Suit.
- Added: Use a Shinespark to climb up from Alcove Across Grapple Block in Burenia Main Hub Tower Bottom with only Speed Booster using Speed Booster Conservation Beginner.
- Added: Use a Shinespark with Gravity Suit to reach Ammo Recharge South at the bottom of Burenia Gravity Suit Tower before the Destroy Gravity Suit Floor event.
- Added: Use Spin Boost And Gravity Suit with different trick strategies to cross the big gap in Burenia Main Hub Tower Middle.
- Added: Use a Shinespark with Gravity Suit to reach the Spider Magnet wall in Burenia Main Hub Tower Middle from the bottom of the room.
- Added: Climb up to the Charge Beam Door in Burenia Main Hub Tower Middle using Gravity Suit and Flash Shift.
- Added: Climb up from the Charge Beam Door in Burenia Main Hub Tower Middle using Gravity Suit, a Slide Jump, Spin Boost and a Wall Jump.
- Added: Allow using Shinesparks in Gravity Suit Tower by storing speed in the upper part of Gravity Suit Room, also when Door Lock rando is enabled.
- Added: Pseudo-Wave Beam to break the blob in Ferenia Wave Beam Tutorial, from the right.
- Added: Use Spider Magnet with Grapple Beam in Ghavoran Spider Magnet Elevator.
- Added: Use Speed Booster to get past the pool of water in Dairon Freezer before turning on the power.
- Added: Various trick alternatives to get past the pool of water in Dairon Freezer with Bomb Jumps.
- Added: Water Bomb Jump in Burenia Underneath Drogyga to get up to the left ledge with Normal Bomb, rated as Intermediate.
- Changed: Wall Jump from Flash Shift for reaching the left Dock to Main Hub Tower Top in Main Hub Tower Middle has been removed; it is now trickless.
- Changed: Wall Jump from Flash Shift for reaching the left Dock to Main Hub Tower Top in Main Hub Tower Middle has been removed; it is now trickless.
- Changed: Avoid treating Gravity Suit as a dangerous resource, by removing the "No Gravity Suit" constraint from the "Perform WBJ" template.
- Changed: Going through Artaria Lower Path to Cataris using Damage Boost no longer requires Morph Ball.
- Changed: Reduced the difficulty of the Wall Jump in Dairon Teleporter to Artaria, to reach the pickup from the teleporter, from Advanced to Intermediate.
- Changed: Using Wall Jump Advanced to climb across Moving Magnet Walls (Small) in Cataris, aka Adam Skip, now correctly requires Spider Magnet.
- Changed: The Upper Tunnel from Burenia Teleport to Ghavoran to Main Hub Tower Middle has been converted from a Morph Ball Tunnel to a Slide Tunnel. In order to use this tunnel with Slide, Gravity Suit is also required.
- Changed: In Burenia Teleport to Ghavoran, using Power Bombs to get back up from Early Gravity Speedboost Room now requires 2 ammo units of Power Bomb. The purpose is to account for using one unit on the way down in the first place.
- Changed: Water Bomb Jump in Artaria First Tutorial, after adding the water has been changed to Infinite Bomb Jump.
- Changed: Infinite Bomb Jump in Artaria Screw Attack Room to jump out of the water under the Recharge Station has been changed to Water Bomb Jump.
- Changed: Water Bomb Jump in Burenia Underneath Drogyga to get the pickup is now Beginner with Cross Bombs.
- Changed: Water Bomb Jump in Burenia Underneath Drogyga to get up to the left ledge with Cross Bomb is now Beginner.
- Changed: Bomb Jumping to the upper part of Ghavoran Map Station Access now requires Water Bomb Jump Intermediate with Normal Bomb and Beginner with Cross Bomb. This was previously trivial with both of those.
- Changed: Bomb Jumping to the upper part of Ghavoran EMMI Zone Exit Southeast with Cross Bombs is changed from trivial to Water Bomb Jump Intermediate.
- Changed: Bomb Jumping to the upper part of Ghavoran EMMI Zone Exit Southeast with Normal Bombs is changed from Infinite Bomb Jump Intermediate to both Water Bomb Jump Intermediate and Diagonal Bomb Jump Intermediate.
- Fixed: Correctly require breaking the blob in Burenia Teleport to Ghavoran to be able to go from Main Hub Tower Middle to Teleport to Ghavoran through the upper Tunnel.
- Fixed: Burenia Hub to Dairon Transport Blob from Below giving the wrong event resource.
- Removed: Use Cross Bombs to skip the blob submerged in water in Artaria Early Cloak room. The point of this connection is to skip breaking the blob, which is no longer dangerous when you have the Morph Ball.

### Metroid Prime

- Changed: Divided the "Other" tab into "Quality of Life" and "Chaos".
- Changed: QoL Game Breaking, QoL Cosmetic, QoL pickup scans, Varia-only Heat Protection and Deterministic RNG settings are now always enabled. A new chaos option "Legacy Mode" has been added as a catch-all replacement, including the PB Refill from 5.8.0.
- Changed: Pickups can be configured to take away some of an item instead of giving more (e.g. missile tanks could take away missiles when collected).
- Removed: One-Way door lock randomizer has been removed. This has actually been the case since 5.3.0!
- Fixed: The "Unlock Save Station doors" option should now correctly unlock them.

#### Logic Database

##### Chozo Ruins

- Changed: Reorganized Morph Ball pickup in Ruined Shrine to better fit database good practices.

### Metroid Prime 2: Echoes

- **Major** - Added: Door Lock randomizer has been added. Note that this feature requires enabling the new patcher.
- Added: New random elevators mode: Shuffle Regions. In this mode, we keep the game world consistent by shuffling the regions around Temple Grounds, and then changing the elevators to match. See [this map](randovania/data/gui_assets/echoes_elevator_map.png) for reference.
- Added: When the new patcher is enabled, Security Station B starts in the post-Dark Samus appearance. This change is supported by logic.
- Changed: Pickups can be configured to take away some of an item instead of giving more (e.g. missile tanks could take away missiles when collected).
- Changed: When the new patcher is enabled, some cosmetic effects are removed from Torvus Temple in an attempt to make it crash less.
- Changed: For Multiworld ISOs, the game name now mentions the session name and world name.
- Removed: The elevator sound effect removal is no longer an option and is now automatically enabled in the appropriate circumstances.
- Fixed: The progress bar when exporting a seed is now much more accurate.

#### Logic Database

- Fixed: Re-Added Vanilla Method to access Storage C to logic.
- Changed: Movement trick level for reaching the door to Security Station B from Bioenergy Production with a NSJ Screw jump extension from Advanced to Beginner.
- Changed: Combat/Scan Dash trick level for reaching the door to Security Station B from Bioenergy Production with a Scan Dash from Expert to Intermediate.
- Added: 142 videos to the logic database
- Added: Method to climb Forgotten Bridge with Jump Off Enemy (Advanced)
- Added: Scan Dash to grab the half pipe item in Dark Torvus Arena with Combat/Scan Dash (Intermediate)
- Added: Method to collect the pickup in Reactor Core using the top Rezbit, Bombs, Bomb Space Jump (Advanced), Standable Terrain (Advanced), Movement (Advanced), and Jump Off Enemies (Expert).
- Added: Method to reach the top cannon in Sanctuary Entrance using Bombs, Space Jump Boots, Bomb Space Jump (Advanced), and Standable Terrain (Advanced).
- Added: Method to collect the pickup in Abandoned Worksite using just Screw Attack, and Screw Attack into Tunnels/Openings (Advanced).
- Added: Method to collect the pickup in Bioenergy Production using Boost Ball, Spider Ball, Screw Attack, and Movement (Advanced).

## [5.8.0] - 2023-06-05

- Added: It's now possible to save rdvgame files for race games. This is not available for multiworld.
- Changed: Use the user's new discord display name instead of their username, for users that migrated.
- Fixed: Batch generation now properly prevents Windows from going to sleep.

### Metroid Prime

- Fixed: Generator unable to pass through one-way permanently locked doors such as the ones in uncrashed Frigate
- Fixed: Exporting games with both Door Lock Rando and Room Rando will now preserve both modifications
- Added: Missile Stations refill Power Bomb. In this version, this is always enabled.

#### Logic Database

- Added: 55 videos to logic database, bringing the total available via the [Video Directory](https://randovania.github.io/Metroid%20Prime/) to 224

##### Tallon Overworld

- Added: Biotech Research Area 1 - Easier gravityless NSJ method from room center to Deck Beta Security Hall
- Added: Root Cave - L-Jump method to reach upper area

#### Magmoor Caverns

- Added: Twin Fires Tunnel - Transport to Talon -> Twin Fires, NSJ & SJ dashes now require standable terrain

##### Phendrana Drifts

- Added: Hunter Cave - Lower Edge Tunnel -> Hunter Cave Access, NSJ requires a slope jump or bomb jump after the grapple point to reach the platform with the doors.
- Added: Hunter Cave - Hunter Cave Access -> Lower Edge Tunnell, NSJ requires an L-Jump to reach the platforms across the water without falling in. Added Gravity logic if falling in (matches Lake Tunnel -> Lower Edge Tunnel).

##### Phazon Mines

- Fixed: Fungal Hall B - Scan dash method now requires scan visor
- Fixed: Ventillation Shaft - Combat dash to climb room now requires door lock rando to be off

## [5.7.0] - 2023-05-05

- Added: Skip usual Door Lock randomizer logic when the only valid lock option is unlocked doors.
- Added: When major/minor mode is enabled, the count of majors and minors is also displayed next to how many items are the in the pool.
- Fixed: Unsupported features are now disallowed from use in Multiworld sessions.

### Cave Story

- Fixed: Exporting on Linux no longer fails due to Rest Area in Plantation using "lounge" instead of "Lounge".

### Metroid Dread

- Fixed: All pickups in the pool are now correctly assigned major or minor.

#### Logic Database

- Fixed: Experiment Z-57's pickup is now a major item location in Major/Minor split.

### Metroid Prime

- Added: Selecting an ISO that isn't for Metroid Prime is now explicitly refused when exporting.
- Fixed: All pickups in the pool are now correctly assigned major or minor.
- Fixed: Room Rando no longer overrides the results of Door Lock Rando when exporting.

#### Logic Database

- Fixed: The Artifact of Truth pickup is now a major location for Major/Minor split.

### Metroid Prime 2: Echoes

- Added: Selecting an ISO that isn't for Metroid Prime 2 is now explicitly refused when exporting.
- Fixed: Energy Tanks are now considered major items in Major/Minor split.

## [5.6.1] - 2023-04-??

- Nothing.

## [5.6.0] - 2023-04-02

- Added: Trick Details popup now lists the usages in each area.
- Added: Opening the Data Visualizer from the Trick Details while customizing a preset now automatically configured the trick filters based on the preset being edited.
- Changed: Setting trick filters in the Data Visualizer based on a preset now sets all tricks, even those at disabled.
- Changed: Optimize Solver by choosing actions in a smarter order. Prefer actions of types that are likely to progress th. Postpone dangerous actions. This should make the solver able to validate seeds where it previously timed out. Solving should in general be faster in general.
- Fixed: Solver bug that made it unable to detect dangerous actions, which could result in some possible seeds being considered impossible.
- Fixed: Searching for Multiworld sessions by name is no longer case sensitive.

### Metroid Prime 2: Echoes

#### Logic Database

- Added: Proper combat requirements for the Amorbis fight.
- Removed: Incorrect and improper connections to and from the Amorbis fight.

### Metroid Prime

#### Logic Database

- Added: 48 videos to logic database, bringing the total available via the [Video Directory](https://randovania.github.io/Metroid%20Prime/) 216

### Metroid Dread

#### Logic Database

- Added: Use Flash Shift and Spin Boost with Wall Jump (Beginner) in Burenia Main Hub Tower Bottom to reach the tunnel.
- Changed: The logic for Spin Boost Room in Ghavoran now requires either the template to fight the Chozo X or Highly Dangerous logic to climb out of the room.
- Changed: Simplified various database connections.
- Changed: All three kinds of Chozo X fights now consider Use Spin Boost a valid means of dodging.
- Fixed: Missile ammo requirement when fighting Chozo X with Storm Missile. The numbers were previously too high and the numbers with and without the combat trick were swapped.
- Fixed: Resolve bug with fighting the Twin Robots fights, where to fight them using only missiles for damage always required both the expert level combat trick and the 153 missiles that are intended for trickless.
- Fixed: Add missing fight requirement to fight the Chozo X in Elun when entering the arena from the left.
- Fixed: Add missing requirement to release the X before leaving Elun.

## [5.5.1] - 2023-02-28

- Added: Game Details now contains a tab describing all door locks, when Door Lock rando is enabled.
- Changed: Certain spoiler tabs in Game Details now only show up when relevant, such as Elevators spoiler only when elevators are shuffled.
- Changed: Generation Order in Game Details is now hidden when there's incompatible settings, such as Door Lock rando.
- Changed: A nicer error message is now given when generating with a preset with configuration errors, such as no starting locations.
- Changed: A nicer error message is now given when an error occurs when loading a game layout file.
- Fixed: Customizing an included preset should properly place the resulting preset nested to that preset.
- Fixed: Customizing a preset should no longer reset where it's been placed at.
- Fixed: Generated games now keep track of extra starting pickups instead of starting items, fixing some cases you'd start with the middle of a progressive chain.
- Fixed: Changing trick filters in the Data Visualizer no longer resets the selected connection.
- Fixed: Using trick filters in the Data Visualizer no longer unnecessarily expands templates or remove comments.
- Fixed: Using trick filters in the Data Visualizer now properly removes extra requirements when tricks are removed.
- Fixed: Hiding the pickup collection message now correctly works for other player's pickups in a multiworld.

### Metroid Prime

#### Patcher Changes

- Fixed: Several soft-locks and janky cutscenes when shuffling the Essence elevator
- Fixed: Research Lab Aether wall not breaking when approached from behind (QoL Game Breaking)
- Fixed: Watery Hall lore scan being replaced with QoL Scan Point text
- Fixed: Escape sequence counting up instead of down
- Fixed: Small Samus spawning in ship instead of on top
- Added: Ridley shorelines, biotech research 2, and exterior docking hangar actors now scale with boss size

#### Logic Database

##### Tallon Overworld

- Fixed: Landing Site - PAL SJF is now only logical if Dock Rando is disabled
- Added: Life Grove - Alternate method to skip Bombs and SJ (Scan Dash Expert) to reach item *Found by Vertigo*
- Added: Life Grove - Trick to skip wallboosts when also skipping SJ and Bombs *Found by Vertigo*

##### Chozo Ruins

- Changed: Main Plaza - Lowered Half-Pipe roll-in to Expert ([See Video](https://youtu.be/ne8ap0xa_UE))
- Changed: Ruined Shrine - Wave door to half-pipe item is now L-Jump instead of R-Jump
- Added: Hive Totem - Fight Skip Intermediate Combat Dash
- Added: Hive Totem - Fight Skip "TAS Walk" Advanced Movement+Knowledge
- Added: Crossway Access West - Advanced Standable Terrain (Skips Morph) *Found by toasterparty*

##### Magmoor Caverns

- Fixed: Twin Fires Tunnel - Combat dash is now only logical if Dock Rando is disabled
- Added: Monitor Station - NSJ Heat Run Expert *Found by JustinDM*
- Added: Twin Fires Tunnel - NSJ Bunny Hop Expert Movement *Found by JustinDM*

##### Phendrana Drifts

- Changed: Quarantine Cave - More detailed Thardus Fight requirements (e.g. Plasma Beam, PBs, Boost)
- Changed: Labs - More detailed combat requirements
- Added: Chozo Ice Temple - Expert NSJ Bombless Climb *Found by MeriKatt*
- Added: Quarantine Cave - Thardus Skip Hypermode Slope Jump *Found by JustinDM*
- Added: Quarantine Cave - Expert R-Jumps to skip grapple *Found by toasterparty*
- Added: Control Tower - SJ/DBJ/BSJ/Wallboost tricks(s) to skip fight both ways
- Added: Transport to Magmoor Caverns South - Alternate NSJ Spider Skip BSJ Advanced *Found by Cyberpod*

##### Phazon Mines

- Fixed: Mine Security Station - Starting Room/Elevator doesn't account for doors locking
- Fixed: Mine Security Station - Entering from Storage Depot A doesn't check for lowered barrier
- Fixed: Metroid Quarantine A - Wallboost doesn't require Spider Ball
- Added: Main Quarry - Intermediate Wallboost to skip Bombs for item
- Added: Main Quarry - Intermediate Knowledge+Movement to skip Bombs for item *Found by toasterparty*
- Added: Metroid Quarantine A - Advanced Dashes to skip PBs
- Added: Metroid Quarantine A - Alternate R-Jump from item to door
- Added: Metroid Quarantine A - NSJ Expert Dashes from item to door
- Added: Fungal Hall Access - NSJ Advanced BSJs *Found by JustinDM*

### Metroid Prime 2: Echoes

- Added: Updated A-Kul's scan with the 2022 Echoes Randomizer tournament winner.
- Added: When the experimental patcher is enabled, Dynamo Chamber and Trooper Security Station now start in post-layer change state.

### Metroid Dread

- **Major** - Added: Door Lock randomizer has been added. In this mode, the weapons needed to open doors in the game are also changed, with full support of our logic database.
- Added: A new cosmetic option for adding an in-game death counter to the HUD.
- Added: Exporting with a custom path now checks for conflicts with the input path.
- Fixed: Ryujinx no longer hangs when stopping emulation.

## [5.5.0] - Skipped

## [5.4.1] - 2023-02-16

- Added: Linux releases are now also published to Flathub.
- Fixed: Canceling the prompt from "View previous versions" no longer causes an error.

## [5.4.0] - 2023-02-06

- Added: Experimental generation setting for staggering the placement of selected pickups.
- Added: Experimental generation setting for removing redundant possible actions.
- Added: Automatic reporting of exceptions for the client, and monitoring for requests to the server.
- Added: New pixel icons for Prime 1 & 2 autotracker
- Added: New 8x3 layouts for all Prime 1 & 2 autotracker styles
- Fixed: The minor/major split setting is obeyed much more accurately by the generator.
- Fixed: Starting with ammo no longer causes all requirements for that ammo to be ignored.
- Fixed: The generator no longer attempts placing pickups based on alternatives to satisfied requirements, such as Missile Expansions for Quadraxis while already having Light Beam.
- Fixed: Minor typos in the UI are fixed.
- Fixed: Canceling certain actions will no longer cause the UI to react as if it were an error.
- Changed: Unsupported features are now restricted to dev builds.
- Changed: Requirements where different amount of the same item, such as both Missile = 5 and Missile = 1, are expected are now properly simplified.

  This results in certain pickup combinations no longer being considered for placement in the generator, such as Sunburst for unlocking the Industrial Site from behind.

### Metroid Prime

- Changed: All included presets now have "Unlocked Save Station doors" enabled.
- Changed: "Unlocked Save Station doors" no longer remove the lock in Chozo Ruins - Save Station 3.

#### Patcher Changes

- Added: CGC Tournament Winners to Artifact Temple lore scan
- Fixed: Chapel IS giving the player lightshow on 2nd pass
- Fixed: Items in every room incompatibility with shuffled essence elevator
- Changed: Always apply Elite Quarters item softlock patch regardless of cutscene skip mode

#### Logic Database

- Fixed: Collecting the Missile Expansion in Burn Dome before the fight no longer causes the generation to fail.

### Metroid Prime 2: Echoes

- Changed: Inverted Aether is now an unsupported feature.

### Metroid Dread

- Fixed: Energy Parts are now considered minor items, and Missile+ Tanks are now considered major items.

#### Patcher Changes

- Changed: Main Power Bomb has a different color than Power Bomb tanks
- Changed: Cutscene in Hanubia - Tank Room was removed because it teleports the player to the lower section, which can softlock the player
- Fixed: You now retain Drogyga's and Corpius's item if you reload checkpoint after defeating them. This eliminates a way of rendering a seed impossible to complete.

#### Logic Database

- Added: New trick "Flash Shift Skip" to account for skipping Flash Shift gates.
- Added: Traverse to the bottom of Ferenia: Space Jump Room Access with some more options.
- Added: Pseudo-Wave Beam (Beginner) for the two blobs in Cataris - Teleport to Dairon.
- Added: Water Bomb Jump to reach the item in Cataris - Teleport to Dairon without Gravity Suit.
- Added: Flash Shift (Intermediate), Morph Ball (Intermediate), and Spin Boost (Beginner) wall jumps for climbing up Experiment Z-57's arena.
- Added: Spin Boost and Slide Jump (Beginner) for climbing the upper part of Experiment Z-57's room.
- Added: Speed Booster Conservation (Intermediate) for climbing to either the top platform or Double Obsydomithon Room in Cataris - Teleport to Artaria (Blue).
- Added: Grapple Movement (Beginner) to climb Cataris - Moving Magnet Walls (Tall).
- Added: Flash Shift (Intermediate), Morph Ball (Advanced), and Spin Boost with Spider Magnet wall jumps to climb Cataris - Moving Magnet Walls (Tall).
- Added: Speed Booster Conservation (Beginner) to collect the lower item in Cataris - Teleport to Ghavoran without Gravity Suit.
- Added: Damage Boost (Intermediate) for reaching the teleport in Cataris - Teleport to Ghavoran with Spider Magnet.
- Added: "Adam Skip" added to logic as Wall Jump (Advanced) in Cataris - Moving Magnet Walls (Small).
- Added: Space Jump method of Cross Bomb Skip (Hypermode) to skip needing Speed for the item in Cataris - EMMI Zone Item Tunnel.
- Added: Spin Boost Movement (Intermediate) and Speed Booster Conservation (Beginner) for getting up Hanubia - Central Unit without Space Jump or Infinite Bomb Jump.
- Added: Spin Boost method to climb Hanubia - Escape Room 3.
- Added: Morph Ball Single-Wall Wall Jumps to get to the Nav Station in Itorash - Transport to Hanubia.
- Added: Flash Shift Skip (Intermediate) with Bombs to skip the Flash Shift gate in Teleport to Ferenia.
- Added: Aim Down Clips (Intermediate/Advanced) to go to and from Storm Missile Gate Room without Morph Ball.
- Added: Shine Sink Clip/Aim Down Clip (Intermediate) and Speed Booster Conservation (Advanced) to reach the bottom of Teleport to Ghavoran from the top level.
- Added: Aim Down Clip (Expert) to reach the blobs in Gravity Suit Tower from the top level.
- Added: Aim Down Clip (Intermediate) in Main Hub Tower Middle to Main Hub Tower Bottom.
- Added: Shine Sink Clip/Aim Down Clip (Intermediate) in Gravity Suit room top door to bottom door.
- Added: Climb Golzuna Tower using Spin Boost and Flash Shift using Wall Jump (Intermediate).
- Added: Movement (Intermediate), Simple IBJ, or Spin Boost to reach top tunnel in Vertical Bomb Maze.
- Added: Flash Shift Skip (Beginner) in Purple EMMI Introduction; (Intermediate) with normal bombs.
- Added: Moving from Ferenia - Transport to Ghavoran to Pitfall Puzzle Room with Spin Boost, Flash Shift, or Speed Booster.
- Added: Using Normal Bomb Jump with a Cross Bomb at the top, for sideways movement, to reach the item in Artaria Proto EMMI Introduction.
- Changed: Increased difficulty of Flash Shift Wall Jump to reach the Raven Beak elevator from Intermediate to Advanced.
- Changed: Simplified many room nodes and connections.
- Changed: Shine Sink Clip in Main Hub Tower Middle to Main Hub Tower Bottom is now Intermediate (from Expert).
- Changed: Using Flash Shift to collect the fan pickup in Burenia Hub to Dairon is now Advanced (from Beginner).
- Changed: All three fan skips are now classified as Movement instead of Infinite Bomb Jump.
- Changed: Convert most of the harder IBJ instances to new Diagonal Bomb Jump trick.
- Changed: Increase difficulty of the few harder IBJs that weren't changed to Diagonal Bomb Jumps. This should better reflect the fact that Intermediate IBJ is applied for performing Simple IBJ with Normal Bombs.
- Fixed: Correctly require Morph Ball in all cases where Power Bombs are used.
- Fixed: Replace some instances of Beginner Infinite Bomb Jump in Ferenia with the Simple Infinite Bomb Jump template. This ensures that the missing bomb or cross bomb item is required.
- Fixed: Reaching the upper tunnel in Ferenia - Speedboost Slopes Maze properly accounts for the ability to destroy the beamblocks using Wave Beam, Diffusion Beam, explosives, or Movement (Beginner)
- Fixed: Usage of Infinite Bomb Jump in Ferenia Separate Tunnels Room now correctly requires the respective Bomb type. The trick is now set at different difficulty depending on which bomb type is being used.
- Removed: Infinite Bomb Jump for reaching Wave Beam Tutorial from the cold rooms.
- Removed: Shinespark in Ghavoran Total Recharge Station North. This one requires either short boost or charging speed in the room to the left. Removing this for now.

## [5.3.0] - 2023-01-05

- Added: You can now open a tracker for other player's inventories in a multiworld session.
- Changed: LogbookNodes are now called HintNodes.

### Metroid Prime

#### Patcher Changes

- Fixed: Spring ball has been nerfed to prevent abusing steep terrain marked as standable.
- Fixed: Spring ball cooldown is now properly reset when morphing/unmorphing.
- Fixed: Vanilla blast shields not being removed in door lock randomizer.

### Metroid Prime 2: Echoes

- Changed: The Auto Tracker icon for Spider Ball now uses the Dark Suit model instead of the Prime 1 model.

#### Logic Database

- Changed: Sand Processing - Screw Attack clip to access the halfpipe from Main Reactor side without Missiles is now Intermediate and without Space Jump (from Expert).
- Fixed: Main Gyro now properly accounts for solving the puzzles.

### Metroid Dread

#### Patcher Changes

- Fixed: Incorrect color during animation of killing an EMMI.

#### Logic Database

- Added: Climbing Z-57 Arena with Spin Boost and Ice Missiles (Beginner).
- Changed: Major/Minor Item Location Updates: Energy Tanks -> Major, Energy Parts -> Minor, Drogyga -> Major, Missile+ Tanks -> Major
- Removed: Water Bomb Jump in Ghavoran - Map Station Access Secret.

## [5.2.1] - 2022-12-01

- Fixed: Exporting Metroid Prime 2 when converting Metroid Prime models now works.
- Fixed: Experimental Metroid Prime 2 patcher no longer errors with some settings.

## [5.2.0] - 2022-12-01

- Added: Help -> Dependencies window, to see all dependencies included in Randovania, including their versions and licenses.
- Added: A warning is now displayed when using presets with unsupported features enabled. These features are not present in the UI.
- Added: When the generated game fails due to the solver, you're now offered to retry, cancel or keep the generated game.
- Changed: Experimental games are no longer available on stable versions.
- Fixed: Solver debug now contains previously missing rollback instances.

### Cave Story

- Nothing.

### Metroid Dread

- Added: The Power Beam tiles in the Artaria EMMI Zone Speed Boost puzzle have been changed to Speed Boost tiles to prevent softlocks.
- Added: Entering Golzuna's arena without releasing the X displays a message explaining why the boss won't spawn.
- Added: All doors locked while fighting an EMMI now unlock immediately upon defeating it.
- Changed: Exporting for Ryujinx now also utilizes the Dread Depackager, for a smaller mod size. This requires an up to date Ryujinx.
- Fixed: You now retain Kraid's item if you reload checkpoint after defeating him. This eliminates a way of rendering a seed impossible to complete.

#### Logic Database

- Added: New Highly Dangerous Logic setting for enabling situations that may be unrecoverable upon saving.
- Added: Cross Bomb alternative for crossing Flash Gates.
- Added: Pseudo-wave beam trick for destroying the bottom blob in Cataris' Central Unit Access.
- Added: Traversal through Ghavoran Total Recharge Station North without Morph Ball, before pulling the grapple block, by destroying the left Enky.
- Changed: Cataris' Thermal Device Room North now forces picking the Energy Tank pickup and the Magnet Wall Thermal Device event before going to the Final Thermal Device, or uses Highly Dangerous Logic.
- Changed: Removed the Cataris EMMI Zone Door Trigger event now that the door remains unsealed.
- Fixed: Going to the red teleporter in Cataris no longer forces needing to use bombs.

### Metroid Prime

- Fixed: The infinite scanning bug has been fixed.

### Metroid Prime 2: Echoes

- Added: A new experimental option, Inverted Aether. In this mode, it's the Light Aether atmosphere that is dangerous! All safe zones are moved to Light Aether, but that's not enough so it's still extremely dangerous. This mode has no logic.

#### Logic Database

- Added: Intermediate Slope Jump and Intermediate Wall Boost to get next to the pickup in Communication Area.
- Added: Beginner Movement for crossing Hall of Combat Mastery from the Portal Side with NSJ Screw Attack after the tunnel is destroyed.
- Changed: Standable Terrain to reach the upper Command Center Access door in Central Mining Station with Space Jump and Screw Attack has had its difficulty decreased from Intermediate to Beginner.

## [5.1.0] - 2022-10-01

- Added: You can now view past versions of the presets and revert your preset to it.
- Added: A Playthrough tab where you can run the validator has been added to the Game Details window.
- Added: Deleting a preset now has a confirmation dialog.
- Added: A development mode for permalinks, to help investigate issues.
- Changed: Discord slash command for FAQ has better usability on mobile.
- Changed: The parent for a preset is now stored in your preferences, instead of in the preset itself.
- Fixed: The solver can no longer consider collecting a location a requirement to collecting itself. This is a regression from 4.3.0.

### Discord Bot

- Added: `/website` command that gives instructions to where Randovania's website is.
- Changed: `/randovania-faq` is now just `/faq`.
- Changed: `/database-inspect` is now just `/database`.

### Cave Story

- Nothing.

### Metroid Dread

- Fixed: The target DNA count is no longer limited to 6 when modifying an existing preset, or changing tabs.
- Fixed: Exporting multiple games at once is not properly prevented with an error message. It was never possible and fail in unclear ways.

#### Logic Database

- Added: Event in Underlava Puzzle Room 2 for breaking the speed blocks so that going between the two parts can be accounted for
- Added: Event for the trigger that reopens the door to Central Unit Access, allowing it logical to go back through
- Added: Other various methods of going through rooms
- Added: New Diffusion Abuse trick for pushing Wide Beam blocks and activating the lava buttons in Cataris.
- Added: Cross Bomb Skip (Advanced) for Dairon's Cross Bomb Puzzle Room item
- Added: Power Bombs method for the Speed Booster Conservation for Dairon's Cross Bomb Puzzle Room item
- Changed: Separated the First Tunnel Blob event into two to account for Diffusion/Wave not needing to be in the tunnel
- Changed: Deleted some unnecessary tile nodes
- Changed: Various instances of Wall Jump (Beginner) to trivial
- Changed: Some Grapple options to include Grapple Movement
- Changed: Some Movement tricks to Climb Sloped Tunnels
- Changed: Some Movement tricks to Skip Cross Bomb
- Changed: Rotating the spinner in Ghavoran - Flipper Room now requires either pulling the grapple block in Right Entrance, or activating the Freezer in Dairon.
- Changed: Allow pickup in Ghavoran Elun Transport Access by charging speed via navigation room
- Changed: Help solver by adding Morph Ball requirment on connections to event to flip the spinner in Ghavoran Flipper Room
- Changed: Shooting occluded objects requires at least Intermediate Knowledge
- Fixed: Accounted for whether the player could have Varia or not when trudging through lava
- Fixed: Accounted for the upper parts of Thermal Device Room North being heated without pressing the lava button
- Fixed: Ghavoran Orange backdoor properly connects to Above Pulse Radar
- Fixed: Purple EMMI Arena properly accounting for Gravity Suit to climb the tower.
- Fixed: Ferenia - Space Jump Room Access properly requires a way of destroying the blocks to get to the lower door.
- Changed: Collecting the item in Burenia - Underneath Drogyga before flooding the room by defeating Drogyga now requires Highly Dangerous Logic to be enabled.

### Metroid Prime

- Fixed: Shuffle Item Position is now properly randomized, along with other things shuffled patcher-side.
- Added: You may now force all Save Station doors to be blue, improving QOL for both random start and door lock rando.

### Metroid Prime 2: Echoes

- Fixed: Exporting multiple games at once is not properly prevented with an error message. It was never possible and fail in unclear ways.
- Added: The winners of the Cross-Game Cup have been added to A-Kul's scan.

## [5.0.2] - 2022-09-19

### Metroid Dread

- Fixed: Exporting Metroid Dread games on the Linux builds no longer causes an error.
- Added: FAQ entry about Speed Booster/Phantom Cloak/Storm Missile not working.
- Added: FAQ entry about Golzuna and Experiment Z-57 spawn conditions.
- Added: FAQ entry about the Wide Beam door in Dairon - Teleport to Cataris.

## [5.0.1] - 2022-09-12

- Fixed: The README and front page now lists Metroid Dread as a supported game.

### Metroid Dread

- Fixed: The differences tab no longer mentions Kraid and Corpius checkpoints being removed, as that's not a thing.
- Fixed: Missing credits in Randovania itself for SkyTheLucario's new map icons.

## [5.0.0] - 2022-09-10

- **Major** - Added: Metroid Dread has been added with full single-player support.
- **Major** - Added: An installer is now provided for Windows. With it rdvgame files are associated to open with Randovania, for ease of use. A shortcut for opening just the auto tracker is also provided.
- **Major** - Changed: The UI has been significantly revamped, with each game having their own section and an easy to use selector.
- Changed: The multi-pickup placement, using the new weighting, is now the default mode. The old behavior has been removed.
- Changed: Error messages when a permalink is incompatible have been improved with more details.
- Changed: The Customize Preset dialog now creates each tab as you click then. This means the dialog is now faster to first open, but there's a short delay when opening certain tabs.
- Changed: Progressive items now have their proper count as the simplified shuffled option.
- Fixed: Hints can now once again be placed during generation.
- Fixed: Exceptions when exporting a game now use the improved error dialog.
- Fixed: Gracefully handle unsupported old versions of the preferences file.
- Fixed: Excluding all copies of a progressive item, or the non-progressive equivalent, no longer hides them from the editor.
- Fixed: Changing the selected backend while it's being used should no longer cause issues.
- Fixed: Unexpected exceptions during generation now properly display an error message.
- Fixed: Trick usage in preset summary now ignores tricks that are hidden from the UI.
- Fixed: /database-inspect command no longer shows EventPickup nodes.
- Fixed: Data Editor is now correctly named Data Editor instead of Data Visualizer.

### Cave Story

- The hints fix affects Cave Story.

### Metroid Prime

- **Major** - Added: Enemy Attribute Rando. Enemy stat values such as speed and scale can be randomized within a range you specify.

### Metroid Prime 2: Echoes

- The hints fix affects Metroid Prime 2: Echoes.

## [4.5.1] - 2022-08-03

- Fixed: The History and Audit Log are now properly updated when joining a game session.
- Fixed: Your connection state is properly updated when joining a game session.

## [4.5.0] - 2022-08-01

- Added: Preferences are now saved separately for each version. This means newer Randovania versions don't break the preferences of older versions.
- Added: Exporting presets now fills in default file name.
- Added: Logging messages when receiving events from the server.
- Changed: Internal changes to server for hopefully less expired sessions.
- Fixed: The discord bot no longer includes the lock nodes.

### Cave Story

- Nothing.

#### Patcher Changes

- Nothing.

#### Logic Database

- Nothing.

### Metroid Prime

- **Major** - Added: Door lock rando. Door locks can now be randomized, with many options to fine-tune your experience. This feature is incompatible with multiworld.
- **Major** - Added: Option to show icons on the map for each uncollected item in the game under "Customize Cosmetic Options..."

#### Patcher Changes

- Fixed: Exporting with `QoL Cosmetic` disabled
- Fixed: Zoid's deadname appearing in credits
- Changed: Patches now consume fewer layers on average

#### Logic Database

- Fixed: Phazon Mining Tunnel now accounts only for Bombs when coming from Fungal Hall B
- Fixed: The Central Dynamo drone event is now accounted for to go through Dynamo Access
- Added: Beginner Wall Boost to lock onto the spider track in Metroid Quarantine A
- Added: Advancing through rooms containing Trooper Pirates now requires either the proper beam(s), basic defensive capabilities (varies slightly by room), or Combat (Intermediate) where appropriate
- Added: Advancing through rooms containing Scatter Bombus now requires Morph Ball, Wave Beam, Movement tricks, or basic defensive capabilities

### Metroid Prime 2: Echoes

- Nothing.

#### Patcher Changes

- Nothing.

#### Logic Database

- Nothing.

## [4.4.2] - 2022-06-05

- Fixed: Generating multiworld games where one Prime 1 player has item in every room while another Prime 1 player doesn't now works properly.
- Fixed: It's no longer possible to configure more than 99 shuffled copies of a major item, as that causes errors.
- Fixed: Using a trick to break a door lock is now properly displayed in the UI.
- Fixed: The description for expansions now mention they can be logical with multi-pickup placement.
- Fixed: The change log tab no longer causes the window to have absurd sizes on macOS.
- Removed: The broken option for enabling required mains for Metroid Prime 1. It was non-functional and incorrectly displayed.

## [4.4.1] - 2022-06-04

- **Major** - Added: When using multi-pickup placement, expansions are now considered for logic.
- Added: New experimental option for a different algorithm for how the generator weights locations for multi-pickup placement.
- Added: "Generate Game" tab now remembers which games and presets were expanded or collapsed.
- Added: The Game Session Window now has a counter for how many pickups it's currently trying to send to the server.
- Changed: Considerable more effort is made to keep hints relevant if there isn't enough things to be hinted in a game.
- Changed: Reduced the lag you get the first time you open the Games tab.
- Changed: Optimized the game generation. As example, Echoes' Starter Preset is 45% faster.
- Changed: Optimized the game validation. As example, Echoes' Starter Preset is 91% faster.
- Changed: The algorithm for how locations lose value over generation has changed. This should have bigger impact in big multiworlds.
- Changed: It's now possible to login again directly in the Game Session Window.
- Removed: The server and discord bot are entirely removed from the distributed executables, reducing its size.
- Removed: Metroid Dread is no longer available in releases, as it was never intended to be considered stable.
- Removed: All auto trackers based on pixel art style were removed by request of their artist.
- Fixed: The "Spoiler: Pickups" tab no longer shows locations that aren't present in the given preset.
- Fixed: The Game Session Window now better handles getting disconnected from the server.

### Cave Story

- Fixed: Hint Locations tab in Help no longer has an empty column named "2".

#### Patcher Changes

- Nothing.

#### Logic Database

- Nothing.

### Metroid Prime

- Added: "Cosmetic" option to force Fusion Suit
- Changed: Converting models from Echoes now always needs to be provided with an ISO.

#### Patcher Changes

- **Major** - Added: Models for Echoes' translators and split beam ammo are now also converted to Prime.
- Fixed: Spawning in Elite Quarters after killing OP no longer spawns the player OoB
- Fixed: Ridley boss random size on PAL/NTSC-J and Trilogy
- Fixed: Many rooms which, when submerged, the water box would be misaligned with the bounding box
- Fixed: Certain rooms where item position randomizer biased towards one side or OoB entirely
- Added: Results screen now shows Randovania version and seed hash

#### Logic Database

- Fixed: Gravityless SJ strat for Cargo Freight Lift to Deck Gamma is no longer dangerous
- Fixed: Main Plaza NSJ Grapple Ledge dash now correctly uses the Wasp damage boost method
- Fixed: Hall of the Elders Boost IUJ typos- BSJ is now IUJ and Combat is now Combat/Scan Dash
- Added: Thardus is now logical if you only have Thermal Visor with the Invisible Objects trick set to Intermediate
- Added: Flaghra now accounts for defeating it both before and after triggering the fight
- Added: Method to reach Main Quarry's crane platform with just Grapple Beam and Beginner Movement
- Added: Method to reach Main Quarry's crane platform with Expert Wall Boosts and Slope Jumps
- Added: Method of getting Crossway with only Boost Ball and Xxpert Movement
- Added: Method of climbing Connection Elevator to Deck Beta gravityless NSJ with Advanced Bomb Jump and Expert Slope Jump
- Added: NSJ/bombless strat of getting Gathering Hall's item with a Hypermode dash
- Added: Method of getting Crossway item with Advanced Bomb Jump and Expert BSJ, Scan Dash, and Standable Terrain
- Added: Method of climbing Reflecting Pool using the Stone Toad's wacky physics as Advanced Movement
- Added: Gravityless NSJ method of leaving Gravity Chamber with Advanced Wall Boost and Expert Slope Jumps and Underwater Movement
- Changed: Increased Elite Quarters BSJ to Advanced
- Changed: Increase lower Great Tree Hall Wall Boost to Hypermode
- Changed: Chozo Ruins Save Station 3 boostless/bombless strat to go through the tunnel has had its difficulty decreased to Advanced Movement and Intermediate Standable Terrain
- Changed: Hive Totem NSJ Slope Jump now uses Beginner Underwater Movement
- Changed: Monitor Station dash to Warrior Shrine is now Beginner with SJ

### Metroid Prime 2: Echoes

- Nothing.

#### Patcher Changes

- Nothing.

#### Logic Database

- Nothing.

## [4.4.0] - Not released

This release was skipped.

## [4.3.2] - 2022-05-13

### Metroid Prime

- Fixed: Lightshow during Chapel IS after Chapel item has been obtained and room has been reloaded

### Metroid Prime 2: Echoes

- Fixed: Significantly reduced lag spikes when loading a room containing Prime1 models.

## [4.3.1] - 2022-05-08

- Added: Phazon Suit hints are now included in the preset description.
- Fixed: Exporting Prime 1 games that have no Phazon Suit no longer fails if it's configured to have a hint.

## [4.3.0] - 2022-05-01

- Added: Destroying door locks is now properly tracked. In Echoes, this means removing a door lock from the back allows for logical access to where you were.
- Added: In Data Visualizer, it's now possible to set tricks to a certain level and simplify all visible connections based on that.
- Fixed: Maximum values for certain preset fields, such as Energy Tank capacity and Superheated Room Probability, can now properly be used.
- Fixed: A race condition with Randovania connected to Nintendont, where Randovania could incorrectly assume the game was idle if memory was read while it was executing the last sent task.
- Fixed: The map tracker now properly handles when multiple nodes gives the same resource/event.
- Changed: Online game list by default only shows 100 sessions, for performance reasons. Press "Refresh" to get all.

### Cave Story

- Nothing.

#### Patcher Changes

- Nothing.

#### Logic Database

- Nothing.

### Metroid Prime

- Added: Option to specify hint for Phazon Suit in Impact Crater (default=Show only area name)
- Added: April Fools Preset
- Added: Map images are now generated and written in the same folder as output ISO when generating room rando seeds and exporting them with spoilers enabled.
- Fixed: Random Superheated, Random Submerged and Dangerous Gravity Suit logic now trigger dialog warning in Multiword sessions
- Fixed: Adjusted min/max boss sizes to prevent softlocks
- Fixed: Default setting for screen Y offset now works
- Changed: The "Items in Every Room" Chaos Option now uses items from the Randovania pool (shows n/293 items when enabled). This means multiworld items can now appear at extra locations, and item text is now consistent with the rest of item placement.
- Changed: Two-way room rando now ensures that all rooms are part of the same network

#### Patcher Changes

- Fixed: Specifying custom heat-damage-per-second now properly affects non-vanilla superheated rooms
- Fixed: Some akward cutscene timing when playing skipped cutscenes in realtime
- Added: Random boss sizes now affects Flaahgra, Plated Beetle and Cloaked Drone
- Changed: Random boss sizes now affects bosses in cutscenes, additionally Omega Pirate's armor plates now scale properly
- Changed: When creating a new save file, the default selection is now "Normal" to help prevent accidentally starting the game on Hard mode
- Changed: Artifacts which do have no need to be collected are removed from the logbook

##### Room Rando
- Added: Include Square Frigate doors and morph ball tunnels during randomization
- Fixed: Crash when opening the map near certain rooms
- Fixed: Crashes due to two large rooms being connected.
- Fixed: Crash when rolling through some doors in morph ball
- Fixed: Central Dynamo reposition soft-lock
- Fixed: Inability to scan vertical doors
- Fixed: Incompatability with "No Doors" + "Room Rando"
- Changed: The door immediately behind the player is unlocked when teleporting to a new room. This gives the player one chance to backtrack before commiting to the warp.

#### Logic Database

- Nothing.

### Metroid Prime 2: Echoes

- Added: Preset descriptions now list custom beam ammo configuration.
- Changed: Optimized how long it takes to export a game that uses Prime 1 models.

#### Patcher Changes

- Nothing.

#### Logic Database

- Nothing.

## [4.2.1] - 2022-04-01

- Fixed: Popup for new changes fixed.

## [4.2.0] - 2022-04-01

- Added: Experimental option to force first progression to be local.
- Added: New pixel icons for the auto tracker.
- Changed: Standard tracker layouts for Prime, Echoes and Corruption now include a few more items.
- Changed: Auto tracker game icons for Echoes beams now use the HUD icons instead of the pickup models.
- Changed: Update to Qt 6.
- Changed: The import preset menu in game sessions now has the presets of a game sorted by name, with the default presets on top.
- Fixed: Randovania no longer hangs on start if there's a loop in the hierarchy of presets.
- Fixed: Generation no longer fails when one player has no pickups assigned during logic.

### Cave Story

- Nothing.

#### Patcher Changes

- Nothing.

#### Logic Database

- Nothing.

### Metroid Prime

- **Major** - Added: In multiworld, pickups from an Echoes player now uses the correct model from Echoes.
- **Major** - Added: **April Fool's Day Special!** New game modification category "Chaos Options" in "Other" tab. Chaos options are patcher-side only, and thus are not accounted for by the seed generator logic.
    - Enable Large Samus
    - Random Boss Sizes
    - Remove Doors
    - Random Superheated Rooms
    - Random Submerged Rooms
    - One-way Room Rando
- Added: Deterministic Maze RNG option for fairer racing
- Fixed: Echoes Combat Visor placed in a Prime player's world now uses the new Combat Visor model.
- Fixed: Deterministic Incinerator Drone RNG setting staying on even when checkbox was unchecked.

#### Patcher Changes

- Fixed: Soft-lock in Artifact Temple with Major Cutscene skips (players could leave during ghost cutscene and abort the layer change)
- Fixed: Items Anywhere could delete Artifact hints in rare cases
- Changed: Updated [Quality of Life documentation](https://github.com/toasterparty/randomprime/blob/randovania/doc/quality_of_life.md)
- Changed: Nerfed "Items in Every Room" (Extra items more likely to be missiles)

#### Logic Database

- Nothing.

### Metroid Prime 2: Echoes

- **Major** - Added: In multiworld, pickups from a Prime player now uses the correct model from Prime.

#### Patcher Changes

- Nothing.

#### Logic Database

- Nothing.

## [4.1.1] - 2022-03-12

- Added: The game details window now displays the Randovania version the game was generated with.
- Added: You can now import a game layout/spoiler file in multiworld sessions.
- Changed: A popup shows up while waiting for the game session list.
- Fixed: The error message when the client is incompatible is now properly displayed.
- Fixed: Player inventory is now properly sent to the server in multiworld sessions.


### Metroid Prime

#### Patcher Changes

- Fixed: Scan visor and X-Ray not displaying properly after taking an elevator when combat visor is shuffled.
- Fixed: Some users receiving OS error when exporting ISO with non-vanilla suit colors.


## [4.1.0] - 2022-03-01

- Added: /randovania-faq command was added to the Discord bot, which sends FAQ messages.
- Added: Randovania now checks if the entire database is strongly connected, allowing for manual exceptions.
- Added: You can now configure the priority given to each major item. Higher values are more likely show up earlier in the progression chain.
- Added: Generation failures now have a lot more details on what was missing for progression, facilitating finding issues with your preset.
- Added: The item pool screen now explicitly tells you expansions are not used for logic.
- Added: Implemented support for changing the title for a game session.
- Added: A button for duplicating a session, including the generated game and all rows.
- Added: Multiworld sessions can now be generated without spoilers.
- Added: Preset descriptions now include if some item has a different number of copies shuffled.
- Changed: Multiworld damage logic incompatibility warning now displays every time.
- Changed: On generation failure, a count of how many nodes are accessible is now displayed.
- Changed: Data Editor now lets you save non-experimental databases with integrity errors.
- Changed: Most command line arguments have been renamed.
- Changed: Simplified the item pool tab, with the usual case now having only a single line per item.
- Changed: Improved the text for quantities for ammo in the item pool tab.
- Changed: Experimental games are only shown in the menu if the option for experimental games is enabled.
- Changed: Only session admins are allowed to copy the permalink of a session.
- Changed: Modified how ConfigurableNodes (In Echoes, the Translator Gates) are handled in logic. This should have no visual differences, other than speeding up generation.
- Changed: Great internal changes were done to how hints are applied to the game. This should have no visible impact.
- Changed: The UI for 1HP Mode now only shows up for Echoes.
- Fixed: Map Tracker now properly handles multiple copies of pickups in all cases.
- Removed: The Database Editor can only be open when running from source. In releases, use `Open -> (Game) -> Data Visualizer` instead.
- Removed: All auto trackers based on pixel art style were removed over concerns about asset licensing.

### Cave Story

- Nothing.

#### Patcher Changes

- Nothing.

#### Logic Database

- Nothing.

### Metroid Prime 1

- Added: Option to use deterministic Incinerator Drone RNG for fairer racing
- Added: Spring Ball. Enable in preset configuration. Must have bombs in inventory to work.

#### Patcher Changes

- Added: QoL Game Breaking - Reserach Lab Aether Pirate now guaranteed to jump through glass when doing room backwards
- Fixed: Players could unmorph in Magmoor Workstation where they should not be able to
- Fixed: Abuse of QoL Game Breaking in Central Dynamo to skip the maze/drone
- Fixed: Exclude Phazon Elite Item from QoL Pickup Scans
- Fixed: Wavesun when playing with shuffled item positions
- Fixed: Main Plaza etank ledge door shield was slightly misaligned
- Fixed: Cannon remaining holstered after grapple when shuffling combat visor
- Fixed: Cannon remaining holstered after a specific type of R-Jump when shuffling combat visor
- Fixed: Unmorphing now returns you to your previous visor instead of default visor when shuffling combat visor for quality of life purposes

#### Logic Database

- Changed: Reduce difficulty of Monitor Station -> Warrior Shrine NSJ/No Bombs to intermediate dash and standable terrain (from advanced dash and expert standable) and included a video.

### Metroid Prime 2: Echoes

- When checking details for a game, the hint spoiler tab now includes the correct text for Dark Temple keys hints.

#### Patcher Changes

- Nothing.

#### Logic Database

- Added: Using Screw Attack as a trickless means to obtain Grand Windchamber item after seeker puzzles

## [4.0.1] - 2022-01-30

- Changed: The UI for 1HP Mode now only shows up for Echoes.
- Fixed: Support for non-NTSC Metroid Prime 1 ISOs restored.

## [4.0.0] - 2022-01-30

- **Major** - Added: Cave Story has been added with full single-player support.
- **Major** - Added: Data Visualizer/Editor now contains a visual representation of the nodes in the area.
This feature comes with plenty of quality of life functionality for editing the database.
- Added: A new tab has been added to the preset editor, Generation Settings, consolidating various settings such as minimal logic, multi-pickup placement, dangerous actions, etc.
- Added: The Logic Database can now have descriptions for nodes.
- Added: Game Details window can now spoil the item order, elevators, translator gates and hints.
- Added: Data Editor can now edit area names.
- Added: Data Editor can now view and edit resources.
- Added: Items now have tooltips in the Auto-Tracker.
- Added: One joke hint.
- Added: Descriptions for Minimal Logic for each game, with a better definition of what Minimal Logic is.
- Added: Randovania is now able to identify for what version of Randovania a given permalink is, if they're similar enough versions.
- Added: Permalinks now contain the seed hash, so Randovania can detect if there's a hash mismatch when importing.
- Changed: In the Game Session Window, the observers tab is now visible by default.
- Changed: The rdvgame file is now considerably more technical in order to require less game-specific code.
- Changed: Editing connections in the Data Editor now has an easier to use selector for non-item resources.
- Fixed: Data Visualizer no longer hides the comment for a single-element Or/And entry.
- Fixed: Data Editor now properly handles areas without nodes.
- Removed: It's no longer possible to delete a game session.
- Removed: It's no longer possible to leave the session when closing the window.

### Metroid Prime

- Added: Start in any (uncrashed) Frigate room
- Added: 1-way cycles and 1-way anywhere elevators can lead to (uncrashed) Frigate rooms
- Added: Essence Death and Frigate Escape Cutscene teleporter destinations can now be shuffled
- Added: Artifact hints can now be configured to show area and room name, just area name, or nothing at all
- Added: Cosmetic Option - Select HUD Color
- Added: Cosmetic Option - Rotate hue of all 4 suit textures and ball glow color
- Added: Cosmetic Option - Set default in-game options like Echoes
- Added: Experimental Option - Shuffle the coordinates of items within their respective rooms. Seeds may not be completable.
- Added: Experimental Option - Add random (non-logical) items to rooms which do not usually have items.
- Added: Shuffle Power Beam
- Added: Shuffle Combat Visor
- Added: New default preset: "Moderate Challenge".
- Changed: Minimal Logic no longer checks for Plasma Beam.
- Changed: Removed "Fewest Changes" preset.
- Changed: Updated "Starter Preset" to better match community preferences.

#### Known Issues:

- Nothing.

#### Patcher Changes

- Added: Support for NTSC-U 0-01, NTSC-J and NTSC-K (Gamecube)
- Added: List of tournament winners on lore scan in Artifact Temple
- Added: QoL Game Breaking now fixes several crashes on Frigate Orpheon
- Added: QoL Game Breaking now fixes the soft-lock in hive totem by making the blocks drop sooner
- Added: Option to disable item loss in Frigate (Enabled by default)
- Added: QoL Pickup Scans - Weeds by item in Landing Site now don't have scan point
- Added: Combat/Scan/Thermal/X-Ray all have unique custom models
- Fixed: Safeguard against blowing past layer limits.
- Fixed: On Major custscene skip, Elite Quarters now stays locked until the player picks up the item. The hudmemo is now tied to the item rather than the death animation.
- Fixed: Ruined fountain not always showing the right scan.
- Fixed: Phazon Suit Small Samus Morph Ball Glow
- Fixed: Vent shaft item not being scannable on QoL Pickup Scans
- Fixed: Automatic crash screen
- Fixed: Wavesun not collecting item/unlocking door
- Fixed: Locked door on Storage Depot B (NTSC 0-02)
- Fixed: Bug in Elite Quarters where game would crash during OP death cutscene if the player changed suit during the fight
- Changed: The vines in arboretum which cover the scan panel remain in the room on the ghost layer to help aid newer players.
- Changed: Exo and Essence stay dead permanently if traversing Impact Crater multiple times
- Changed: Increased Maximum Missile/Etank/Capacity for seeds with more expansion count than is available in vanilla

#### Logic Database

- Fixed: Magma Pool - Added missing suit or heated runs trick requirement for non-grapple methods of crossing the room
- Fixed: HAT - Updated spawn node
- Fixed: Quarantine Cave - Properly model when the fight is required and when it is not
- Fixed: Bug where Biohazard Containment didn't check Power Conduit Requirements if Super Missiles were available
- Fixed: Typo in Frozen Pike - Hunter Cave Access requires Slope Jump (Advanced), not Single-Room OoB (Advanced)
- Added: New Event - Gravity Chamber Item (Lower)
- Added: New Trick Category - Infinite Speed
- Added: Magma Pool - Added standable terrain method to cross the room with a video example
- Added: Main Plaza - Hypermode Dash to get Grapple Ledge
- Added: Elite Quarters - BSJ to skip scan visor
- Added: Reactor Core - NSJ Gravityless Bomb Jumps
- Added: Cargo Freight Lift - NSJ Gravityless Boost or Bombs climbs
- Added: Flick BSJ in watery hall OoB
- Added: NSJ Bombless Lower GTH Climb (Wallboost)
- Added: NSJ Bombless Quarantine Cave Elevator Spider Skip
- Added: NSJ Bombless Gravity Chamber Escape (Gravity Wallboost)
- Added: NSJ Bombless Lower Phen's Edge
- Added: NSJ Bombless Frozen Pike (Mid-Section)
- Added: NSJ Bombless Life Grove (Wallboost)
- Added: NSJ Bombless HOTE Climb (Boost IUJs)
- Added: NSJ Bombless Elite Control Access (Wallboost)
- Added: Elite Control Access Item (Damage Boost)
- Added: Central Dynamo Item w/ Infinite Speed
- Added: Bomb jump to skip grapple in Biotech Research Area 2
- Added: Great Tree Hall - Jump Off Enemies Bomb Jump (Advanced) to reach GTC NSJ
- Added: Wallboost FCS Climb
- Added: Logic for Traversing Twin Fires Tunnel to Workstation NSJ Gravity
- Added: Logic for Traversing Twin Fires Tunnel to Workstation NSJ Bombless
- Added: Logic for Traversing Twin Fires Tunnel to Workstation Missileless Grappless
- Added: Gravityless Grappless Morphless method for crossing FCS
- Added: Waste Disposal Wallboosts
- Added: Climb Connection Elevator to Deck Beta Gravityless
- Added: Combat Requirements for Essence fight
- Added: 2 Additional NSJ methods for reaching FCS item
- Added: Lava Lake Item NSJ Combat Dash
- Added: Triclops Pit Item SJ Beginner Standable
- Added: 3 new ways to climb Tower of Light (L-Jump, R-Jump, Slope Jump)
- Added: Underwater Movement (Beginner) to get to Tower Chamber with Space Jump
- Added: Underwater Movement (Intermediate) for NSJ Tower Chamber
- Added: Frigate Crash Site climb with Space Jump and L-Jump (Intermediate) and Standable Terrain (Beginner)
- Added: More logical paths for Ice Ruins West NSJ
- Added: Ice Ruins West Middle-Left Rooftop to Item Combat/Scan Dash
- Added: Beginner L-Jump to reach Main Quarry Save Station
- Added: Main Quarry Crane Platform to Waste Disposal NSJ Advanced Combat Dash
- Added: Main Quarry Crane Platform to Item Intermediate Scan Dash
- Added: Expert Gravity Wallboost to get to Tower Chamber
- Added: Beginner Gravity Wallboost to get to Watery Hall
- Added: Expert Trick for NSJ+Boost Crossway
- Added: Movement (Intermediate) to skip Spider Ball in Crossway
- Added: L-Jump to skip SJ on 3rd tier of ore processing puzzle
- Added: NSJ Ore Processing with Spider+Bombs (Expert)
- Added: Bombless Ore Processing Puzzle with Wallboost(Advanced)
- Added: Phendrana Canyon Hypermode Boost
- Added: NSJ Combat Dash (Expert) to Temple Entryway from lower part of room
- Added: Various tricks in Uncrashed Frigate
- Added: Ore Processing Door To Elevator Access A to Storage Depot B Standable L-Jump with Power Bombs
- Added: Combat logic for Dynamo Access and Elite Control Elite Pirate fights
- Added: Intermediate/Advanced Standables to enter/escape Elite Control after/without triggering Elite Pirate
- Added: Logic now can expect players to play in just scan visor, using bombs to open doors
- Added: Knowledge/Combat (Intermediate) trick to skip needing Power Beam for Exo fight
- Changed: Renamed Misc Logic Option to "Allow Dangerous Gravity Suit Logic"
- Changed: Increased difficulty of Connection Elevator to Deck Beta DBJs to Advanced
- Changed: HAT Wallboosts can be done using Gravity at the same difficulty
- Changed: Removed under-used "Complex Movement" trick category
- Changed: All Gravityless Slope Jumps are now categorized as "Underwater Movement without Gravity", as opposed to just NSJ ones
- Changed: Knowledge (Beginner) to Traverse Magmoor Workstation without Varia
- Changed: Magma Pool - Gravity Suit lava dive difficulty was reduced to L-Jump (Intermediate) and Standable Terrain (Beginner)
- Changed: Hall of the Elders - Now properly model needing to kill the 1 ghost to leave the room. Chargeless 1 ghost fight combat difficulty reduced to beginner.
- Changed: Added requirement for X-Ray Visor or Invisible Platforms to Triclops Pit Item NSJ tricks
- Changed: Monitor Station climb to Warrior Shrine Bomb Jump difficulty changed from Advanced to Intermediate
- Changed: Monitor Station NSJ Combat Dash to Warrior Shrine lowered difficulty from Advanced to Intermediate
- Changed: Increase the difficulty of Tower of Light climb with combat dash from 'Beginner' to 'Intermediate' lowered Standable Terrain from 'Intermediate' to 'Beginner'
- Changed: Frigate Crash Site Climb Space Jump Slope Jump Standable Terrain difficulty was reduced to Standable Terrain (Beginner)
- Changed: Removed Slope Jump and Standable requirement from Ice Ruins West NSJ
- Changed: Main Quarry Save Station NSJ Movement difficulty from Beginner to Intermediate
- Changed: Main Quarry Crane Platform to Waste Disposal Standable/Slope Jumpe no longer requires L-Jump
- Changed: Main Quarry Crane Platform to Waste Disposal NSJ Scan Dash difficiulty from Advanced to Intermediate
- Changed: Ore Processing Storage Depot B to Waste Disposal NSJ Standable difficulty from Intermediate to Beginner
- Changed: Ore Processing Storage Depot B to Waste Disposal R-Jump to L-Jump
- Changed: Elite Research Spinners without Boost from Advanced to Intermediate
- Changed: Ore Processing Door To Elevator Access A to Storage Depot B Standable difficulty from Intermediate to Advanced
- Changed: Sun Tower Early Wild now requires Intermediate Knowledge on all methods
- Changed: Less damage required for Watery Hall with Gravity Suit

### Metroid Prime 2: Echoes

- Changed: Minimal Logic no longer checks for Light Suit or Agon Keys.

#### Patcher Changes

- Fixed: Exporting an ISO when Randovania is in a read-only path now works properly.
- Added: Ability to set a custom HUD color

#### Logic Database

- Changed: Shrine Access Seeker Door without Seekers is now Hypermode (from Expert).


## [3.2.2] - 2022-01-17

- Fixed: Presets for unknown games (for example, from a dev version of Randovania) are now properly ignored.

## [3.2.1] - 2021-10-23

- Fixed: The spin box for starting Energy Tanks no longer goes above 14.
- Fixed: Errors from the Prime 1 patcher are now properly displayed in error messages.
- Fixed: Converting presets from previous games should no longer cause invalid expansion ammo count.
- Fixed: Converting presets with multiple major items that give ammo no longer cause incorrect per-expansion ammo count.
- Fixed: Changing the default beam in Echoes no longer throws an error with invalid included ammo.
- Fixed: Sky Temple Keys on Guardians/Sub-Guardians are now properly counted for the item pool size.
- Fixed: Sky Temple Keys on Guardians/Sub-Guardians now appears on the preset description.
- Fixed: Safety check that there's enough available locations for all non-progression at the end of generation has been re-added.
- Changed: Improved error message for certain kinds of invalid permalinks.
- Changed: Presets with negative ammo count for expansions are invalid.

### Metroid Prime

#### Patcher Changes

- Fixed: PAL ISOs now correctly work again.

## [3.2.0] - 2021-10-16

- **Major** - Added: The Logic Database can now have comments in requirements.
- **Major** - Changed: Expansions contents are now configured directly, instead of being calculated from a target.
- Added: Files in the "Previously generated games" folder now includes the name of the games used.
- Added: Custom names for Prime 1 elevators
- Added: Support for Minimal Logic has been added for Metroid Prime and Metroid Prime 3.
- Added: New auto tracker layouts for Metroid Prime 2, with two lines and three lines.
- Changed: Force one specific certificate root when connecting to the server.
- Changed: Custom elevator names across both games now used throughout the entire UI
- Changed: Data Editor now raises an error if two Pickup Nodes share the same index.
- Changed: When changing Echoes Goals, the slider of the number of keys is now hidden when "Collect Keys" goal is not selected.
- Changed: Customizing the item pool causes permalinks to not get as long as before.
- Changed: The Qt theme was changed, as the previous one had serious issues on certain platforms and certain elements.
- Fixed: Items that include ammo are now configurable to provide up to the ammo's capacity.
- Fixed: Certain invalid permalinks are now properly recognized as invalid.
- Fixed: In connections editor, changing a requirement to "And/Or" no longer places ui elements in the wrong place.
- Removed: Metroid Prime 2: Echoes FAQ entry about the weird hint categories, as the issue has been fixed.
- Removed: Menu option to open STB's Echoes item tracker in a new window.

### Metroid Prime - Patcher Changes

- Added: New Nothing model.
- Added: Missile Expansions for yourself has a 1 in 1024 of being shiny.
- Fixed: Mine security station softlock so that defeating the purple pirates first doesn't fail to switch the room to the non-cutscene layer.
- Fixed: Qol scan for Ice Ruins West pickup.
- Fixed: Warp-to-start crash.
- Changed: Fewer forced popup alert for multiworld purpose, and popups now lasts 3s instead of 5s.

#### Cutscene Skips

- Added: Cutscene skip for arboretum gate (competitive+).
- Added: Mine Security Station now longer force switches to Combat Visor.
- Changed: Shorelines Tower cutscene skip is now Minor.
- Changed: Workstation cutscene is now Competitive.
- Changed: Wave panel cutscene in Main Quarry is now Competitive.
- Changed: Elevator leaving cutscenes back are now Major.

### Metroid Prime 2: Echoes - Patcher Changes

- Added: Cosmetic option to customize hud color.
- Fixed: Scanning hints now displays the correct, edited categories.

### Metroid Prime - Logic Database

- Added: Method of reaching pickup in Root Cave from Arbor Chamber with a Dash (Intermediate and above).
- Added: Knowledge (Beginner) trick to leave Central Dynamo without completing the maze or fighting the drone.
- Added: Additional Lower Mines NSJ logic.
- Added: Movement tricks for logical forced damage in Magmoor Caverns, Phazon Mines, and Impact Crater.
- Added: Tricks for climbing Research Lab Aether NSJ
- Added: Tricks for traversing Magmoor Workstation bombless NSJ
- Added: More detailed boss/combat logic
- Fixed: Shorelines tower item being accessible from Ruins Entryway and not Temple Entryway.
- Fixed: Backwards Lower Mines logic
- Fixed: Ice Ruins West NSJ logic now accounts for adult sheegoth layer
- Fixed: Added missing requirements for releasing the metroid in Research Lab Aether

### Metroid Prime 2: Echoes - Logic Database

- Added: Method of climbing halfpipe in Meeting Grounds with Space Jump, Screw Attack, and Standable Terrain (Beginner and above)
- Added: Method of killing Quad MBs using Bombs or Power Bombs and Combat (Beginner)
- Added: Method of killing Quad MBs using Screw Attack (Space Jump) and Knowledge (Beginner)
- Added: Requirement to either kill the Quad MBs or defeat Spider Guardian in order to collect the item in Hall of Combat Mastery in the intended way
- Fixed: A few broken Dark Forgotten Bridge paths have now been fixed.
- Changed: Simplified Meeting Grounds logic slightly, by removing the redundant Top of Halfpipe node
- Changed: Killing Quad MBs now uses a template, as it's a complex set of requirements repeated in three separate rooms

### Discord Bot (Caretaker Class Drone)

- Changed: Room images uses two-way arrows if a connection is two-way, instead of two arrows.

## [3.1.4] - 2021-09-19

- Changed: Force one specific certificate root when connecting to the server.
- Fixed: Checking for updated versions will no longer close Randovania when no internet connectivity is present.
- Fixed: The server will properly reject clients with mismatched versions.

## [3.1.3] - 2021-09-19

- Added: Dialog that shows all enabled tricks in a preset and a list of all rooms that have some combination of tricks that ends up active in that preset.
  - This dialog can be accessed by right-clicking a preset on the "Generate Game" tab, or by pressing the "..." menu in the "Game Details" window.
- Added: Multiworld Help entry regarding maximum number of players.
- Added: Metroid Prime FAQ entry regarding the forced popup alert.
- Changed: Long lines of requirements (Check for all artifacts in Artifact Temple) are now word wrapped.
- Changed: When changing Echoes Goals, the slider of the number of keys is now hidden when "Collect Keys" goal is not selected.
- Changed: In the description of Prime 1 presets, Quality of Life now comes before Game Changes.
- Changed: Clarify that only "Two-way, between areas" guarantees that all areas are accessible.
- Changed: Progress bar when generating a game now reports how many actions were taken, instead of how many items are left.
- Fixed: Nodes with no outbound connections now clearly display this in the visualizer, instead of an error.
- Fixed: Updated multiworld damage warning to mention Magmoor Caverns as well.

### Discord Bot (Caretaker Class Drone)

- Added: The bot now responds to permalinks, presets and rdvgame files sent via direct messages.
- Added: Response for permalinks now offers the permalink's presets for download.
- Changed: `/database-inspect` area responses now has a node selection.

## [3.1.2] - 2021-09-15

- Fixed: In game session, pressing the "Generate game" button no longer errors.

### Discord Bot (Caretaker Class Drone)

- Changed: The response to `.rdvgame` files now include the seed hash and permalink.
- Changed: `/database-inspect` response now includes an image of the requested room layout.

## [3.1.1] - 2021-09-12

- Added: When importing a preset in a game session, there's now an option to import directly from a file.
- Added: In game session, it's now possible to export a preset directly to a file.
- Added: In game session, there's now a "Generate game (no retries)" button. This option attempts generation only a single
time, before giving the error message of why it failed. It's useful for investigating bad presets.
- Changed: When multiworld generation fails, the error message is now clearer on which players haven't reached the end.
- Changed: Preset summaries have been split better into categories.
- Removed: The "Never" option for dangerous actions has been removed from the UI, as it currently doesn't work.

### Discord Bot (Caretaker Class Drone)

- Changed: `/database-inspect` response is now more readable and includes the name of who requested it.

## [3.1.0] - 2021-09-05

- **Major** - Added: Setting for requiring a number of actions/progression before artifacts are placed, to prevent early artifacts.
  - Default Prime 1 presets now default to 6 minimum progression for artifacts.
- **Major** - Added: Setting for controlling how dangerous checks are handled in logic.
- Added: Setting for toggling the pickup scan QOL adjustments.
- Added: The seed hash label in Game Sessions is now selectable.
- Added: One joke hint, requested in 2019.
- Added: Data Visualizer now only shows target nodes for selection that are non-impossible.
- Added: Data Visualizer now highlights nodes that have a path to the selected node.
- Added: Improved the error message when the patcher executable is somehow missing.
- Added: New entries to the Multiworld Help for collecting items and cross game.
- Fixed: Randovania no longer errors when the last selected preset is for a hidden game.
- Fixed: Quality of Life page link in Metroid Prime preset customization is now fixed.
- Fixed: The tracker now properly restores states for games other than Echoes.
- Fixed: Fixed a crash that sometimes occurs when deleting presets.
- Fixed: Generator now directly accounts for events weighting actions.
- Changed: Removed customization of Qt theme for decreasing whitespace.
- Changed: Upgrades in the tracker fills an entire column first, instead of filling rows first.
- Changed: Tracker now properly saves the preset used when persisting the state.

### Metroid Prime - Patcher Changes

- Added `Pickup Scans` option to toggle the patching of item locations so that they can always be scanned.
- Magmoor Workstation item scannable through the purple door (QoL Pickup Scan)
- Fixed shorelines tower item custom scan sometimes showing the incorrect text for certain models
- Certain pickups now always have the popup alert on collection during multiworlds.
- If there are multiple pickups for other players next to each other, these pickups are forced to have a popup alert, so Randovania can properly detect they were picked up.
- Fixed PCA crash patch not being applied when playing small samus.

#### Cutscene Skips
- Added `Competitive` cutscene skip option.
- Moved Shorelines Tower cutscene to major (it sometimes has a reposition that is sometimes useful in routing)
- Removed Main Quarry Combat Visor switch
- Speed up opening of gate in ice temple
- Speed up opening of gate in sun tower
- Fixed Thardus cutscene skip softlock

### Metroid Prime - Logic Database

- Added: Method of reaching Ruins Entryway from Plaza Walkway in Phendrana Shorelines with a Dash (Intermediate).
- Added: Easier NSJ trick to climb Ruined Courtyard using the water puzzle platforms.
- Added: Charge Beam requirements were added to the following rooms with combat trick alternatives:
    - (Beginner) Elite research - Phazon Elite
    - (Beginner) Research Entrance
    - (Intermediate) Hall of the Elders - Wave and Ice bomb slots
    - (Intermediate) Sunchamber - Ghosts fight
    - (Intermediate) Mine Security Station with >= 200 energy
    - (Advanced) Mine Security Station
- Fixed: Main Plaza door to Plaza Access is now properly a normal door, instead of a permanently locked door.
- Fixed: Sun tower now requires Knowledge (Intermediate) to collect the Sunchamber layer change event without falling down.
- Fixed: Removed broken/redudant trick for reaching Temple Entryway ledge using cutscene reposition
- Fixed: Trivial logic for Plaza Walkway to Ruins Walkway
- Fixed: Replaced Bomb Jump (Intermediate) with Dash (Beginner) trick to cross the gap to reach the Courtyard Access door in Ice Ruins West.
- Fixed: NSJ logic now accounts for stalactite in Ice Ruins West.
- Fixed: Crossing the gap by Specimen Storage door no longer sometimes requires L-Jump (Intermediate) instead of Beginner.
- Changed: Improved readability of Ruined Courtyard logic.
- Changed: Reorganized Sunchamber logic to improve usage by generator/solver.
- Changed: Picking up Sunchamber Ghosts item NSJ is now L-Jump (Beginner) instead of Intermediate.
- Changed: Crossing TFT to TF with Gravity+SJ now requires Movement (Beginner)
- Changed: FCS Item Scan Dash method is now Intermediate without SJ.
- Added: FCS Grapple strat - Movement (Beginner)

### Metroid Prime 2: Echoes - Patcher Changes

- Added: A-Kul's scan in Sky Temple Gateway now displays a list of previous tournament winners.
- Changed: Echoes now uses a different game ID when saving ISOs with menu mod enabled, preventing issues from incompatible save files.
- Changed: The elevator sound effect is never removed when elevators are vanilla, ignoring the preference.

### Metroid Prime 2: Echoes - Logic Database
- Added: Method of reaching the pickup in Reactor Core with Space Jump, Bombs, Spider Ball, and Standable Terrain (Intermediate and above).
- Fixed: Lore Scan in Meeting Grounds no longer believes that Boost is required to scan it.
- Fixed: Reactor Core has been cleaned up slightly.
- Fixed: Spawn point in Accursed Lake is now correctly set.

### Discord Bot (Caretaker Class Drone)

- Added: The `/database-inspect` command to send the logic of a room to the channel.
- Added: Messages with rdvgame files also get a reply with a summary of the preset.
- Changed: Responses with preset descriptions no longer pings the original message.

## [3.0.4] - 2021-08-10

- Added: Game Sessions now have an accessible audit log, which includes whenever a player accesses the spoiler log.
- Added: Metroid Prime 1 racetime.gg rooms are now viewable in the racetime.gg browser, with filters for each game
- Fixed: Importing a permalink from the racetime.gg browser while a race is currently in progress now selects the correct racetime.gg room

## [3.0.3] - 2021-08-08

- Fixed: "Open FAQ" in the main window now works correctly.
- Fixed: Pressing Yes to ignore invalid configuration now works correctly.
- Changed: Randovania now silently handles some invalid configuration states.
- Changed: Improved handling of corrupted repository for old preset versions.

## [3.0.2] - 2021-08-05

- Added: In-game crashes in Metroid Prime now automatically show the error screen.

- Changed: Game Sessions - The window now uses docks for the different parts, meaning you can resize, reorder and even split off.

- Changed: Use different colors for artifact hints in Metroid Prime, for better readability on both scan box and logbook.

- Fixed: Exporting a Metroid Prime ISO with Warp to Start enabled and starting at certain elevator rooms no longer fails.

## [3.0.1] - 2021-08-01

- Changed: Disabled the option to stop exporting a Prime 1 ISO to avoid crashes.

- Fixed: Server will now re-authenticate with Discord, preventing users from logging with the incorrect account.

- Fixed: Game Sessions - History entries with invalid locations no longer cause error messages.

## [3.0.0] - 2021-07-30

-   **Major** - Metroid Prime 1 is now fully supported, including multiworld and auto tracker!

-   **Major** - Presets are now presented in a tree view, with custom presets being nested under another one. They're also saved separately from Randovania data.

-   **Major** - The auto tracker now have support for different layouts, with their own assets and game support. New themes with icons similar to the game were also added, provided by MaskedKirby.

-   Added: Credits in Metroid Prime 2 now contains a list of where all non-expansions were placed, including possibly other player's for a multiworld. The credits now takes 75 seconds instead of 60 to accomodate this.

-   Added: Button to export the presets used in a game file.

-   Added: Add text description to unusual items in the Item Pool tab.

-   Added: New Help tab with information on how to read the Data Visualizer.

-   Added: In the Map Tracker, it's now possible to right-click a location to see a path from last action to it.

-   Added: A menu option to open the logs folder.

-   Added: The timeout limit is now progressively more forgiving, the more timeouts that happen.

-   Added: Button to set all gates to "Random with Unlocked' for Prime 2.

-   Changed: The items in the starting items popup is now sorted.

-   Changed: Customizing Dark Aether damage is now considered by logic.

-   Changed: Pickup visibility method is now configured in the Item Pool tab.

-   Changed: Multiworld connection is slightly more conservative when giving items.

-   Changed: Updated the Multiworld Nintendont for hopefully more stability.

-   Changed: The session history in multiworld now has different columns for the players involved, pickup and where the pickup was. It's also possible to sort the table by any of these fields.

-   Changed: The ISO prompt dialog now remembers your last used vanilla ISO, for when you delete the internal copy. When opening the file pickers, these start now with the paths from the input fields.

-   Changed: Many Spin/Combo boxes no longer react to the mouse wheel when not focused.

-   Fixed: Closing the dangerous settings warning via the X button is now properly recognized as "don't continue".

-   Fixed: Hint Item Names no longer breaks if you swap games while the table is sorted.

-   Fixed: Hint Item Names now properly list Artifacts and Energy Cells.

-   Fixed: Map Tracker now properly handles unassigned elevators.

-   Fixed: Trick names in the preset are always sorted.

### Metroid Prime 2 - Logic Database Changes

-   **Major** - "Suitless Ingclaw/Ingstorm" trick added to cover traversing rooms with either Ingclaw Vapor or Ingstorm.

#### Added

-   Method of getting over the gate in Mining Station A in reverse with Space Jump and Screw Attack (Expert and above).

-   Method of bypassing the breakable glass in Sand Processing from Main Reactor with Space Jump and Screw Attack (Expert and above).

-   Method of climbing to the top level of Main Gyro Chamber with Space Jump, Screw Attack, and Bombs, and no Scan Visor (Advanced and above).

-   Method of climbing the Sand Processing bomb slot with a Slope Jump for Bombless Bomb Slots (Advanced and above).

-   Method of leaving Dark Agon Temple by opening the gate from OoB with Single Room OoB, Slope Jump, Standable Terrain, Bomb Space Jump, Space Jump, and the Agon Keys (Expert and above).

-   Great Bridge:
    - Method of reaching Abandoned Worksite door with Space Jump and Extended Dash (Advanced and above).
    - Method of reaching Abandoned Worksite and Torvus Map Station doors from Temple Access Dark door with Boost Ball and Boost Jump (Advanced and above).
    - Method of reaching the pickup with Screw Attack and Single Room Out of Bounds (Expert and above).

-   Method of Crossing Grand Windchamber (both ways) Without Space Jump using Extended Dash (Hypermode).

-   Method of reaching the pickup in Watch Station:
    - With Space Jump, Screw Attack, and Single Room OoB (Expert and above).
    - With only Space Jump and Single Room OoB (Hypermode)

-   Alpha Blogg now has proper requirements for multiple difficulties.

-   Method of Bomb Slots without Bombs in Sanctuary Fortress/Ing Hive - Controller Access/Hive Controller Access without Space Jump (Expert and above).

-   Methods of crossing Torvus Bog - Fortress Transport Access with Gravity Boost or Bombs (No Tricks/Advanced and above).

-   Method of traversing Vault without Space Jump or Screw Attack using Extended Dashes (Advanced and above).

-   Method of reaching Windchamber Gateway item with only Scan Visor using Extended Dashes (Expert and above).

-   Method of reaching Kinetic Orb Cannon in Gathering Hall using Extended Dashes (Expert and above).

-   Method of reaching the pickup in Accursed Lake with a dash (Advanced and above).

-   Method of reaching Temple Security Access from the portal in Aerial Training Site with an Extended Dash (Hypermode).

-   Method of reaching the pickup in Mining Plaza with an Extended Dash (Hypermode).

-   Method of completing the Main Gyro Puzzle with only Space Jump and Screw Attack (Advanced and above).

#### Changed

-   Reaching the pickup in Temple Transport B with a Wall Boost is now Hypermode (from Expert).

-   Reaching the pickup in Path of Roots with only Bombs is now Expert (from Hypermode).

-   Reaching the portal in Hydrodynamo Shaft with Air Underwater and Screw Attack is now Hypermode (from Expert).

-   Reaching the pickup in Dark Torvus Arena with a Roll Jump is now Hypermode (from Expert).

-   Trial Grounds, reaching the door:
    - From the portal with Space Jump and a Slope Jump is now Beginner (from Intermediate).
    - From the left safe zone with a Dash is now Intermediate (from Expert) and without anything is now Advanced (from Expert).

-   Opening the Seeker Lock without Seekers in Mine Shaft is now Advanced (From Expert)

-   Opening the Seeker Lock without Seekers in Plain of Dark Worship is now Expert (From Hypermode).

-   Reaching the Windchamber Gateway Door from Windchamber Tunnel with a Boost Jump is now Hypermode (From Expert).

-   Reaching the pickup in Medidation Vista with a Boost Jump is now Expert (From Advanced).

-   Quadraxis and Boost Guardian now have proper health and item requirements with tricks disabled.

-   Activating Controller Access rooms Bomb Slots without Bombs is now Advanced (from Expert).

-   Reaching the Abandoned Worksite/Brooding Ground door from the bridge in Dark/Forgotten Bridge with an Extended Dash is now Hypermode (from Expert).

-   The initial Terminal Fall Abuses in Vault from the scan portal are separate from the final and are now Advanced (from Expert).

-   Catacombs NSJ dash to Transit Tunnel South has been modified to account for Scan Visor, with the original difficulty being raised to Advanced (from Intermediate).

-   Undertemple Shaft NSJ dash from bottom to top of cannon is now Intermediate (from Advanced).

-   Morph Ball is no longer required to reach the portal from the Echo Gate in Profane Path Scan Dash method.

-   Various Standable Terrain tricks (Dark Agon - Portal Site, Temple Grounds - Sacred Path) have been lowered to Beginner/Intermediate (from Advanced). This is to
    attempt to fix an old database limitation from before tricks had their own difficulty levels.

-   The dashes in Gathering Hall from Transit Tunnel South/West to the Kinetic Orb Cannon are now Intermediate (from Advanced).

-   The Bomb Space Jump NSJ to reach Abandoned Worksite in Great Bridge is now Expert (from Hypermode).

-   The dash to reach the portal in Aerial Training Site from Central Hive Transport West is now Hypermode (from Expert).

-   The dash to leave Hive Temple after Quadraxis via Security Station is now Hypermode (from Expert).

-   The dashes in Command Center (top level) and Accursed Lake without Space Jump are now Beginner (from Intermediate).

-   The dash in Mining Station A to reach Temple Access without Space Jump or Missiles is now Advanced (from Intermediate).

-   The dashes in Trial Grounds to Dark Transit Station without Space Jump are now Advanced (from Intermediate).

-   The dashes in Undertemple Shaft to reach Sacrificial Chamber Tunnel (and back) are now Advanced (from Intermediate).

-   The dash in Hall of Combat Mastery to reach the upper area after the glass is now Advanced (from Intermediate).

-   Bomb Guardian now has proper logic when shuffling Power Beam.

## [2.6.1] - 2021-05-05

-   Changed: Invalid values for the Multiworld magic item are ignored when detecting if the game is properly connected.

-   Fixed: "One-way anywhere" no longer shows up twice in preset warnings for multiworld

-   Fixed: Changing starting location to Ship or Save Stations now works again.

-   Fixed: Torvus Gate elevator is now properly hidden instead of Dark Torvus Ammo Station.

## [2.6.0] - 2021-05-02

-   **Major** - Added: New elevator randomization settings:
    * New mode: *One-way, elevator room with replacement*. One way elevator, but loops aren't guaranteed.
    * Select which elevators can be randomized.
    * Select possible destinations for *One-way, anywhere*.
    * Randomize Sky Temple Gateway, Sky Temple Energy Controller, Aerie Transport Station and Aerie elevators. *Warning*: These rooms have some details you must consider. Please read the elevators tab for more information.

-   **Major** - Added: The Energy Controllers in Agon Wastes, Torvus Bog and Sanctuary Fortress are always visible in the map, regardless if map is revealed by default. All regions are also always available for selection. This allows the light beam warps after U-Mos 2 to always be used.

-   **Major** - Added: An user preference (in *Customize in-game settings*) for the map to display names of unvisited rooms.
    When randomizing elevators, the elevator rooms are excluded to prevent spoiling their destinations. An option were added to disallow displaying names entirely, since otherwise you can use a Map Station to find the names.

-   Added: An option to disable the elevator sound effect, preventing it from playing endlessly in certain cases.

-   Added: When a crash happens, the game now displays an error screen instead of just stopping.

-   Added: The *Hint Item Names* tab now supports switching between all 3 Prime games.

-   Added: An option to use an experimental new pickup placement logic, able to place multiple pickups at once.

-   Added: Two additional joke hints. (Thanks CZeke and Geoffistopheles)

-   Added: It's now possible to add Infinite Beam Ammo, Infinite Missiles and Double Damage to the item pool.

-   Added: Player names are now colored yellow in hints.

-   Changed: Elevator names in the tracker uses their customized names, not the vanilla ones.

-   Changed: Optimized Randovania startup time and extensive logging of what's being done during it.

-   Changed: Improve scan text for expansions.

-   Changed: Some hints in multiworld games now also include the player names.

-   Changed: Missiles, Power Bombs and Ship Missiles are now only in logic after their respective main launcher, even if it's not required in game.

-   Changed: You can add up to 99 of any expansion to the pool, up from 64.

-   Fixed: The *Logic damage strictness* multipliers are no longer applied twice.

-   Fixed: *Up to* relative hints are no longer converted into *exactly* if the actual distance matches the displayed number.

-   Fixed: Dark Torvus Bog - Portal Chamber is no longer silently ignored as a starting location.

-   Fixed: Charging your beam to shoot when out of ammo now works even when customizing the ammo type required.

-   Fixed: Having the maximum number allowed of an expansion in a preset no longer causes permalink errors.

-   Fixed: Fixed the game defaulting to Combat Visor after an elevator.

-   Fixed: Multiworld spoiler logs now use 1-indexed player names for locations.

-   Removed: Using Dark Visor as the starting visor is no longer supported. (Game crashes on unmorph for unknown reasons)

### Logic Database Changes

-   Added: Method of reaching the pickup in Hive Gyro Chamber with Space Jump, Boost Ball, and a Boost Jump (Expert and above).

-   Added: Method of climbing Torvus Grove with Space Jump, Screw Attack, and Standable Terrain (Advanced and above).

-   Added: Method of reaching cannon in Great Bridge with Boost Ball and a Boost Jump (Expert and above).

-   Added: Method of reaching the main part of Hall of Combat Mastery with a Scan Dash and after blowing up the glass (Intermediate and above).

-   Added: Method of activating the portal in Portal Terminal with Screw Attack, Slope Jump, and No Bombs or Space Jump (Expert and above).

-   Added: Method of climbing Sacred Bridge with Bombs and a Bomb Space Jump (Advanced and above).

-   Changed: Logic paths that require Screw Attack without Space Jump now make sure to not have Space Jump to be valid.

-   Fixed: Spawn point of Aerie Transport Station is now the door, making DS2 required to take the elevator there.

## [2.5.2] - 2021-02-28

-   Added: The number of items in the pool is now included in the summary.

-   Fixed: Shuffling Combat Visor with item acquisition popups enabled no longer errors.

## [2.5.1] - 2021-02-26

-   Added: Drag and dropping rdvgame and rdvpreset files into the main Randovania window now imports that game file and preset, respectively.

-   Added: Discord bot now posts summary whenever a preset is attached to a message.

## [2.5.0] - 2021-02-19

-   Changed: Preset summary now only include differences from vanilla game.

-   Changed: The relative hint using an item category has been replaced with a relative hint using an area, with up to distance.

### Logic Database Changes

#### Added

-   Method of climbing Sanctuary Temple from the bottom with Bombs and Spider Ball (Intermediate and above).

-   Method of climbing Sanctuary Temple from the bottom with Screw Attack and Single Room Out of Bounds (Expert and above).

-   Method of reaching Worker's Path from the top level in Sanctuary Temple with Scan Visor and an Extended Dash (Expert and above).

-   Method of reaching Windchamber Gateway from Windchamber Tunnel in Grand Windchamber with a Boost Jump (Expert and above).

-   Method of reaching Temple Access in Mining Station A with a Boost Jump (Advanced and above).

-   Method of reaching pickup in Temple Access (Sanctuary) with Space Jump, Screw Attack, and Standable Terrain (Intermediate and above).

-   Method of climbing Temple Access (Sanctuary) with Space Jump, standing on a Rezbit, and dashing off the other Rezbit (Expert and above).

#### Changed

-   Increased weight for Energy Tanks to be selected as progression.

-   Reaching the pickup in Path of Roots from Torvus Lagoon with Gravity Boost, Space Jump, and a Slope Jump is now Intermediate (from Beginner).

-   Reaching the pickup in Grand Windchamber with Space Jump, Screw Attack, Slope Jump, Standable Terrain is now Advanced (from Intermediate).

-   Bomb Jumping over the 2nd light block heading to Hall of Eyes is now Intermediate (from Beginner).

-   Energy Tank requirements for Chykka have been lowered.

#### Fixed

-   Reliquary Grounds now has proper requirements for reaching Ing Reliquary with Light Suit.


## [2.4.2] - 2021-02-08

-   Fixed: Randovania no longer crashes if the connected Dolphin stops emulation.

## [2.4.1] - 2021-02-06

-   Added: Detect if the internal game copy was modified by a future version of Randovania, prompting for the user to press "Delete internal copy".

-   Changed: An error popup now shows up when exporting an ISO fails.

-   Removed: "Automatically track inventory" toggle, as the functionality was already removed.

-   Fixed: Randovania now considers any inventory item with amount above capacity, or capacity above the strict maximum as the game not being connected.

-   Fixed: Error message when the server rejects your client version not being displayed.

-   Fixed: Setting beam ammo expansions to 0 pickups no longer hides the boxes.

## [2.4.0] - 2021-02-01

-   **Major** - Added: The visor and beam you start the game equipped with is now configurable.

-   **Major** - Changed: In multiworld, items are now delivered at the same time as the message. It should also no longer fail to send with Nintendont.

-   Added: Additional joke hints were added.

-   Added: Method to climb to the portal Base Access with just Screw Attack (Intermediate and above).

-   Added: Method to reach the pickup in Grand Windchamber with Space Jump, Screw Attack, and a Slope Jump (Intermediate and above).

-   Added: Method to traverse Ventilation Area B from Bionenergy Production without Bombs by Screw Attacking into the tunnel and destorying the barriers with Missiles (Advanced and above).

-   Added: Method to reach the pickup in Path of Roots from Torvus Lagoon without Morph Ball (Beginner and above).

-   Added: Method to enter the tunnel in Underground Tunnel to Torvus Temple from Torvus Grove with an Instant Morph (Advanced and above).

-   Added: Method to reach the halfpipe pickup in Dark Torvus Arena with Space Jump and a Roll Jump (Expert and above).

-   Added: Method to climb to the upper level in Biostorage Station with Bomb Space Jump (Advanced and above).

-   Added: Method to reach the pickup in Grand Windchamber with a Space Jump, Bomb Space Jump, and a Scan Dash (Expert and above).

-   Added: Method to climb Mining Station B with Space Jump and a Slope Jump (Expert and above).

-   Added: Method to reach the portal in Mining Station B with Space Jump, Scan Visor, and Dashing for Single Room OoB (Expert and above).

-   Added: Method to cross Bitter Well to Phazon Site with Wall Boosts (Hypermode).

-   Added: Method to reach the bomb slot in Training Chamber with Gravity Boost and Air Underwater (Advanced and above).

-   Added: Method to open activate the Bomb Slot in Training Chamber with Darkburst or Sonic Boom (Hypermode).

-   Changed: Auto tracker internally uses a configuration file for the item positions.

-   Changed: The item pool tab when customizing presets now can edit major items directly.

-   Changed: Defeating Quadraxis with Power Bombs is now Advanced (from Beginner).

-   Changed: Bypassing the statue in Training Chamber from the back with Screw Attack and a Bomb Space Jump is now Expert (from Advanced).

-   Changed: Escaping Hive Temple without Spider Ball is now Expert (from Hypermode).

-   Changed: Bomb Space Jump in Great Bridge/Venomous Pond to reach Abandonded Worksite/Brooding Ground is now Expert (from Hypermode).

-   Changed: Using Seeker Missiles now requires either Combat Visor or Dark Visor.

-   Changed: Bomb Slots without Bombs in Sand Processing, Main Gyro Chamber, and Vault are now Advanced (from Expert).

## [2.3.0] - 2021-01-08

-   Added: Method to enter tunnels in Transit Tunnel East/Undertransit One from Catacombs/Dungeon to Training Chamber/Sacrificial Chamber with an Instant Morph (Intermediate and above).

-   Added: Method to reach the pickup on the Screw Attack wall in Aerial Training Site with a Roll Jump (Expert and above).

-   Added: Method to reach the pickup in Abandoned Worksite from the tunnel with a Boost Jump (Advanced and above).

-   Added: Method to bypass the statue in Training Chamber from the back with Screw Attack and a Bomb Space Jump (Advanced and above).

-   Added: Methods to reach the pickup in Mining Station B with Space Jump, Screw Attack, and Standable Terrain or after the puzzle with a Bomb Jump (Advanced and above).

-   Changed: In multiworld, keybearer hints now tells the player and broad category instead of just player.

-   Changed: Dark Alpha Splinter no longer strictly requires Power Beam.

-   Changed: Crossing Main Gyro Chamber with Screw Attack before stopping the gyro is now Hypermode (from Expert).

-   Changed: Phazon Grounds and Transport to Agon Wastes (Torvus) Seeker Locks without Seekers are now Expert (from Hypermode).

-   Fixed: Properly handle invalid ammo configurations in preset editor.

-   Fixed: Randovania no longer instantly crashes on macOS.

-   Fixed: Logic properly considers the Transport A gate being gone after entering from that side in Random Elevators.

## [2.2.0] - 2020-12-20

-   Added: 1 HP Mode, where all Energy Tanks and Save Stations leave you at 1 HP instead of fully healing.

-   Added: Added a detailed report of the generator's state when a game fails to generate.

-   Fixed: Generator will no longer ignore players that have no locations left. This would likely cause multiworld generation to fail more often.

-   Fixed: Error messages are properly shown if a game fails to generate.

-   Fixed: Alerts are now properly saved as displayed.

-   Fixed: Errors in the default preset no longer prevent Randovania from starting.

-   Changed: Optimized game generation, it now takes roughly 2/3 of the time.

-   Changed: Optimized game validation, it now also takes roughly 2/3 of the time.

-   Changed: Relative hints no longer cross portals.

-   Changed: In multiworld, keybearer hints now instead tells the player the item is for, instead of a category.

-   Changed: Decreased the chance of Power Bombs being late in a game.

-   Changed: Account name are updated every time you login via Discord.

-   Changed: Warning about dangerous presets in Multiworld sessions now include the player name.

-   Changed: Roll Jump in Meditation Vista to reach the pickup is now Hypermode (from Expert).

## [2.1.2] - 2020-12-05

-   Added: The Item Pool size now displays a warning if it's above the maximum.

-   Changed: The minimum random starting items is now considered for checking the pool size.

-   Fixed: Being kicked from an online session would leave the window stuck there forever.

-   Fixed: Bulk selecting areas for starting location no longer includes areas that aren't valid starting locations.

## [2.1.1] - 2020-12-02

-   Added: A prompt is now shown asking the user to install the Visual C++ Redistributable if loading the Dolphin backend fails.

-   Fixed: Changing ammo configuration breaks everything.

-   Fixed: Patching ISOs should work again.

-   Fixed: Clean installations can select presets again.

## [2.1.0] - 2020-12-02

-   Changed: Multiworld session history now auto-scrolls to the bottom

-   Changed: The lowest level for a trick is now called "Disabled" instead of "No Tricks".

-   Changed: Minimum Varia Suit Dark Aether is now 0.1, as 0 crashes the game.

-   Changed: Permalinks are now entirely different for different games.

-   Changed: Preset summary now specifies if hidden model uses ETM or random item.

-   Added: A very basic visualization of the map to the tracker.

-   Added: Trick Details can now be used with all 3 games.

-   Fixed: Changing a trick level to No Tricks no longer cause inconsistent behavior with the permalinks.

-   Removed: Intermediate path for reaching item in Main Reactor from Security Station B door without Screw Attack since it was broken and impossible.

-   Changed: Renamed "Before Pickup" to "Next to Pickup" in various locations for more clarity


## [2.0.2] - 2020-11-21

-   Added: Starting locations tab has checkboxes to easily select all locations in an area

-   Added: The map tracker now supports random elevators, translator gates and starting location.

-   Changed: The pickup spoiler in game details is now sorted.

-   Fixed: Multiworld sessions should no longer occasionally duplicate messages.

-   Fixed: Custom safe zone healing should now work in multiworld sessions.

-   Fixed: Occasional error with switching an observer into a player.

## [2.0.1] - Skipped

## [2.0.0] - 2020-11-15

This version is dedicated to SpaghettiToastBook, a great member of our community who sadly lost her life this year.

Her contributions to Randovania were invaluable and she'll be missed.

---

-   **Major** - New game mode: Multiworld. In this co-op multiplayer mode, there's one different world for each player which is filled with items for specific players.

-   **Major** - Tricks are more organized and can be customized more precisely to a player's desire.

### General

-   Removed: Presets no longer have a global trick level. Each trick is now configured separately.

-   Added: Options for configuring usage of new tricks:
    - Bomb Jump (renamed from Difficult Bomb Jump)
    - Bomb Slot without Bombs
    - Boost Jump
    - Combat
    - Difficult Movement
    - Extended Dash
    - Knowledge
    - Open Gates from Behind
    - Respawn Abuse
    - Screw Attack into Tunnels
    - Seeker Locks without Seekers
    - Single Room Out of Bounds
    - Standable Terrain

-   Changed: The following trick level difficulties were renamed:
    - Trivial -> Beginner
    - Easy -> Intermediate
    - Normal -> Advanced
    - Hard -> Expert
    - Minimal Checking -> Minimal Logic

-   Changed: Replaced Beginner Friendly with Starter Preset, which is now the default preset.

-   Fixed: Energy Tanks can now properly be used as progression.

### Hints

-   Added: Relative hints, where an item is described as being some rooms away from another item or room.

-   Added: Guaranteed hints which tells in which areas (Agon Wastes, Ing Hive, etc) contains the keys for each of your dark temples.
    These hints are placed purely randomly, similarly to the guaranteed Temple Bosses hints.

-   Added: Free hint spots after generation now prefer items from late in progression instead of pure random.

-   Removed: Hints with green item names/joke item names have been removed.

-   Removed: Temple Keys are no longer hinted by progression-based Luminoth lore hints.

-   Changed: All games now have precisely 2 joke hints, which no longer randomly replace a progression hint.

-   Changed: Hints from keybearer corpses now uses a broader category, which leaves unclear if it's an expansion or not.

### GUI

-   Added: An automatic item tracker based on a Dolphin running on the same computer or a special Nintendont build on the same Wifi.

-   Added: A dark theme has been added. It can be toggled in the Advanced menu.

-   Added: Requirements in the logic database can now use templates of requirements, allowing for easy re-use.

-   Added: Data Editor can now edit all fields of a node, from type, name and all type specific fields.

-   Added: Data Visualizer and Editor now can operate in the included database for Prime 1 and 3.

-   Added: The Data Editor now displays a warning if you're closing with unsaved changes.

-   Added: Randovania can generate a game by importing permalinks directly from a race on racetime.gg.

-   Added: Some tricks now have a description on the Trick Details popup.

-   Fixed: Some complex combination of requirements with different depths now are displayed correctly.

-   Fixed: The Data Visualizer no longer opens behind the Customize Preset window when using the Trick Details popup.

-   Changed: After generating a game, the details shows up in a new window instead of in a new tab.

-   Changed: In game details, the permalink is now placed inside a line edit, so the window doesn't stretch with long permalinks.

-   Changed: All cosmetic game changes are now configured in the same dialog as the in-game options.

### Quality of Life

-   Added: A button in the Open menu now opens the folder where previously generated games are placed.

-   Added: Charge Beam and Scan Visor now use their respective models in game instead of Energy Transfer Module.

-   Added: The rate of healing for Safe Zones is now configurable.

-   Fixed: Removed Aerie Access and Credits from possible starting locations.

-   Changed: The Mission Final screen now includes the seed hash instead of Permalink, as many permalinks are bigger than the screen.

-   Changed: The elevator scan now includes the world of the connected area.

### Internals/Developer

-   Added: Energy Tanks have doubled weight for the generator.

-   Added: It's now possible to set the default spawn point of an area.

-   Fixed: Fixed solver when an event only connects to a pickup, but that pickup has connections from other nodes.

-   Fixed: The Data Editor no longer errors when saving after creating a new node.

-   Fixed: Certain combinations of item requirements with damage requirements weren't being processed correctly.

-   Fixed: Duplicated requirements are now properly removed when simplifying requirements.

-   Fixed: Exclude from Room Randomizer is now properly set, restoring many logic paths.

-   Changed: Better error messages when there are references to unknown resources in the database.

-   Changed: The `database` command is no longer a subcommand of `echoes`. It also has the `--game` argument to choose which database to use.

-   Changed: The `_locations_internal` field is no longer needed for .rdvgame files.

### Logic Database changes

#### Added

-   General:
    - Methods to open all Seeker Missile Doors with Screw Attack (Advanced and above).
    - Method to activate most Bomb Slots without Bombs (Advanced and above).
    - Dark/Light/Annihilator doors and Dark/Light portals require either ammo or Charge Beam.

-   Sanctum, method to fight Emperor Ing without Spider Ball (Hypermode).

-   Transport A Access, method of reaching Temple Transport A door with a Wall Boost (Advanced and above).

-   Abandoned Base, method of reaching portal with Space Jump and Screw Attack (Intermediate and above).

-   Accursed Lake, method of collecting the item and leaving with Morph Ball, Light Suit, Gravity Boost, and Reverse Air Underwater (Advanced and above).

-   Hall of Honored Dead, method of leaving through the Morph tunnel without Space Jump (Expert and above).

-   Industrial Site, method of opening the gate to Hive Access Tunnel from behind with just Charge Beam (Intermediate and above).

-   Ing Windchamber, method of completing the puzzle with Power Bombs instead of Bombs (Beginner and above).

-   Landing Site, method of reaching Service Access door:
    - With Bombs and Screw Attack (Intermediate and above).
    - With Space Jump and Bomb Space Jump (Intermediate and above).

-   Meeting Grounds, method of reaching the tunnel with Space Jump and a Bomb Space Jump (Intermediate and above).

-   Temple Assembly Site:
    - Methods of reaching Dynamo Chamber door with a Bomb Jump (Beginner and above), a Dash (Intermediate and above), or a Roll Jump (Advanced and above).
    - Methods of reaching the portal without moving the light block with Single Room Out of Bounds and either Screw Attack or Space Jump (Expert and above).
    - Method of leaving from the portal with Single Room Out of Bounds and Screw Attack (Expert and above).

-   Windchamber Gateway:
    - Method of reaching the item with a Boost Jump (Advanced and above) and returning with an Extended Dash (Expert and above).
    - Method of reaching Path of Eyes door from Grand Windchamber door with an Extended Dash (Advanced and above).

-   Bioenergy Production, method to reach Storage C door or item from top level with Extended Dash (Expert and above).

-   Central Station Access/Warrior's Walk, method of climbing the ledge with an Instant Unmorph Jump (Hypermode).

-   Crossroads, method to reach the item from the half pipe with just Screw Attack (Advanced and above).

-   Dark Transit Station, method to reach the ledge from Duelling Range with a Bomb Jump (Beginner and above).

-   Portal Access, method of crossing to Judgement Pit using Screw Attack without Z-Axis (Beginner and above).

-   Doomed Entry, method to climb room with Space Jump and Screw Attack (Beginner and above).

-   Feeding Pit:
    - Method of reaching Ing Cache 1 door with Space Jump and Screw Attack (No Tricks and above).
    - Method of climbing to Watering Hole door without any items (Expert and above).
    - Method of escaping the pool using Light Suit and a Bomb Space Jump no Space Jump or Gravity Boost (Hypermode)

-   Main Reactor, method of reaching Dark Samus 1 fight from Ventilation Area A door with Space Jump, Bombs, and a Bomb Space Jump (Intermediate and above).

-   Mining Station B:
    - Method to climb to the Seeker door without Morph Ball and with Space Jump (Beginner and above).
    - Method to reach the portal without breaking the rock with Single Room Out of Bounds and Screw Attack (Expert and above).

-   Sandcanyon, method to reach the item with Space Jump and Single Room Out of Bounds (Expert and above).

-   Transport Center/Crossroads, method to climb the halfpipe with Space Jump (Advanced and above).

-   Abandoned Worksite:
    - Method of reaching the item with a Bomb Space Jump without Space Jump (Advanced and above).
    - Method of reaching the tunnel from Forgotten Bridge with a Slope Jump (Intermediate and above).

-   Catacombs:
    - Method to reach the Bomb Slot with Air Underwater and Screw Attack (Advanced and above).
    - Method to reach Transit Tunnel East with a Combat/Scan Dash (Advanced and above).
    - Method to reach the portal with Screw Attack (Intermediate and above).
    - Method to reach Transit Tunnel East/South with Morph Ball, Gravity Boost, and Reverse Air Underwater (Advanced and above).
    - Method to reach Transit Tunnel South with Jump Off Enemy (Advanced and above).

-   Dark Arena Tunnel, method of reaching either door with Screw Attack and Single Room Out of Bounds (Advanced and above).

-   Dark Forgotten Bridge:
    - Method to perform the gate clip to Dark Falls/Dark Arena Tunnel with a Ledge Clip Jump (Hypermode).
    - Method to reach Bridge Center from Putrid Alcove door with only Scan Visor (Advanced and above).
    - Method to reach Brooding Ground door from the bridge before rotating and with an Extended Dash (Expert and above).

-   Forgotten Bridge:
    - Method to reach Abandoned Worksite door from the bridge before rotating and with an Extended Dash (Expert and above).
    - Method to reach Bridge Center with Morph Ball, Gravity Boost, and Reverse Air Underwater (Advanced and above).

-   Gathering Hall:
    - Method to reach the Kinetic Orb Cannon with Gravity Boost and Bombs (Expert and above) or Gravity Boost and Space Jump (Beginner and above).
    - Method to reach Transit Tunnel South from Transit Tunnel West with Morph Ball, Gravity Boost, and Reverse Air Underwater (Advanced and above).
    - Method to reach the Spider Ball tracks with Morph Ball, Gravity Boost, and Reverse Air Underwater (Advanced and above).
    - Methods to escape the halfpipe after draining the water with Space Jump and Bomb Space Jump or Space Jump and Screw Attack (Advanced and above).

-   Great Bridge, method of reaching the lower Temple Access door from Path of Roots door with Screw Attack and Slope Jump (Intermediate and above).

-   Main Hydrochamber/Hydrodynamo Station, methods to climb rooms without Gravity Boost and with Air Underwater (Advanced and above), Space Jump, and Screw Attack (Hypermode).

-   Meditation Vista, methods of reaching the item with a Boost Jump (Advanced and above), Roll Jump (Expert and above), or Extended Dash (Hypermode).

-   Path of Roots, method of reaching the item using:
    - Morph Ball, Bombs and Space Jump (Advanced and above).
    - Morph Ball, Gravity Boost, and Reverse Air Underwater (Advanced and above).
    - Morph Ball, Bombs, and Standable Terrain (Hypermode).

-   Plaza Access, method of reaching the doors and the item with Screw Attack and Single Room Out of Bounds (Advanced and above).

-   Portal Chamber (Light World), method of reaching the portal from Torvus Lagoon door with Screw Attack and Single Room Out of Bounds (Advanced and above).

-   Putrid Alcove, method of getting the item and leaving without any items (Expert and above).

-   Sacrificial Chamber, method of crossing gap to Sacrificial Chamber Tunnel with Extended Dash (Expert and above).

-   Torvus Grove, method of climbing the room without Boost Ball (Expert and above).

-   Torvus Plaza:
    - Method of getting the item without Boost Ball and/or Spider Ball (Advanced and above).
    - Method of leaving the room with Space Jump and Bombs (Advanced and above).

-   Torvus Temple, method of reaching the pirate fight from the lower level with Screw Attack and Single Room Out of Bounds (Advanced and above).

-   Training Chamber:
    - Method to exit the spinner with Power Bombs instead of Bombs (Beginner and above).
    - Method to climb to the top of the statue with Gravity Boost and Bombs (Intermediate and above).
    - Method to climb to the top of the statue with Space Jump, Scan Dash, and Underwater Dash (Advanced and above).
    - Method to climb to the top of the statue with Space Jump and Extended Dash (Expert and Above).

-   Underground Tunnel, method to access Torvus Temple from Torvus Grove with Screw Attack (Expert and above).

-   Undertemple, method to have PB Guardian break PB door using bombs (Advanced and above).

-   Undertemple Access, method of reaching the item using Screw Attack and Jump Off Enemy (Hypermode).

-   Venomous Pond, method to reach the key from the Save Station with Screw Attack and Standable Terrain (Beginner and above).

-   Aerial Training Site, methods to cross the room from various nodes with Dashes, Roll Jumps, and Extended Dashes (Intermediate/Expert and above).

-   Aerie, method of collecting the item:
    - Without entering the Dark World (Expert and above).
    - With only Screw Attack (Beginner and above).

-   Dynamo Access, method to cross over the Spider Track with Space Jump and Standable Terrain (Beginner and above).

-   Dynamo Works:
    - Method of collecting the item with a Roll Jump and Instant Morph (Expert and above).
    - Method of reaching the upper door with a Bomb Space Jump (Beginnner and above).

-   Grand Abyss, methods of crossing the gap with Boost Jump (Advanced and above) or Extended Dash (Expert and above).

-   Hall of Combat Mastery:
    - Method of collecting the item with a Wall Boost (Expert and above).
    - Methods of reaching the item, and skipping the Spider Track to and from Central Area Transport East with Screw Attack (Intermediate and above).

-   Hive Entrance, method of reaching the Flying Ing Cache with Screw Attack and Single Room Out of Bounds (Hypermode).

-   Hive Dynamo Works:
    - Method of collecting the Flying Ing Cache item and leaving with Space Jump and Scan Visor (Advanced and above).
    - Method of reaching the Flying Ing Cache from portal side and vice versa with Screw Attack and Single Room Out of Bounds (Expert and above).

-   Hive Summit, method of reaching the portal:
    - With Space Jump and Standable Terrain (Intermediate and above).
    - With Space Jump, Boost Ball, Boost Jump, and Out of Bounds (Expert and above).

-   Hive Temple:
    - Method of fighting Quadraxis with Power Bombs instead of Bombs (Beginner and above).
    - Methods of leaving the room without Spider Ball after Quadraxis with Boost Ball or Space Jump (Hypermode).

-   Judgment Drop, method of reaching the portal with Space Jump and Single Room Out of Bounds (Expert and above).

-   Main Research, method of fighting Caretaker Drone without Bombs (Expert and above).

-   Reactor Core, method of reaching the item with only Space Jump (Expert and above).

-   Sanctuary Entrance, method to reach the cannon to the item with only Morph Ball, Spider Ball, and Power Bombs (Advanced and above).

-   Vault Attack Portal, method to cross either direction with just Screw Attack (Expert and above).

-   Watch Station, method of accessing the Spider Ball track to Watch Station Access door and Sentinel's Path door and back with an Instant Morph (Intermediate and above).

-   Watch Station Access, methods to cross the pit in either direction using:
    - Boost Ball and Boost Jump (Advanced and above).
    - Space Jump, Scan Visor, and Scan Dash (Advanced and above).

-   Workers Path, method of crossing the room from Sanctuary Temple with a Boost Jump (Advanced and above).

#### Fixed

-   Scan Visor Requirements:
    - Dash Requirements in many rooms
    - Grand Abyss Bridge terminal
    - Sand Processing item
    - Staging Area terminal
    - Torvus Lagoon terminal
    - Trooper Security Station Event coming from Communication Area
    - Various Dash Requirements

-   Dark Aether Damage Requirements have been added to every room in the Dark World.

-   Morph Ball requirements added to Morph Ball Doors and various rooms.

-   Invisible Objects and Dark Visor Requirements:
    - Screw Attack without Space Jump in Unseen Way (Intermediate and above)
    - Screw Attack without Space Jump in Phazon Grounds (Advanced and above)

-   Entrance to Agon Map Station now requires Bombs, Power Bombs, or Boost Ball if coming from either direction, or Screw Attack and Space Jump as well if coming from Mining Plaza.

-   Added Charge Beam and Beam Ammo Requirements to Profane Path and Sentinel's Path.

-   Sand Processing:
    - Now requires items to climb the room before draining the sand: Space Jump, with a Bomb Jump (Beginner and above) or with Screw Attack (Intermediate and above)
    - Screw Attacking into the tunnel is now Expert (from Hypermode).

-   Portal Site:
    - Now does not require the gate open to enter from Portal Access.
    - Now does not require the gate closed to enter from Crossroads.

-   Service Access now properly includes Wall Boost to Meeting Grounds from Landing Site on Advanced.

#### Changed

-   Many nodes with missing requirements have been updated/cleaned up.

-   Simplified nodes in many rooms for ease of logic navigation.

-   Various tricks have been changed to more accurately represent the required method.

-   Abandoned Base, Bomb Jump to transport is now Advanced (from Intermediate).

-   Accursed Lake, Dash to Safe Zone from Flying Ing Cache is now Intermediate (from Beginner).

-   Communication Area:
    - Standable Terrain to reach the item is now Beginner (from Intermediate).
    - Screw Attack without Space Jump to reach Storage Cavern A is now Beginner (from Intermediate).
    - Double Bomb Jump up Standable Terrain is now Intermediate (from Advanced).

-   GFMC Compound, Extended Dash to reach the item on the Ship without Space Jump is now Expert (from Hypermode).

-   Grand Windchamber, reaching the pickup with Terminal Fall Abuse after solving the Ing Windchamber puzzle is now Beginner (from Intermediate).

-   Path of Eyes, Bomb Jumps to get over Light blocks are now Beginner (from Intermediate).

-   Service Access, crossing upper tunnel without Boost Ball is now Advanced (from Intermediate).

-   Temple Assembly Site, method to reach the item with Screw Attack is now Beginner (from Intermediate).

-   Agon Temple, Slope Jumps to skip the fight barriers are now Beginner (from Advanced).

-   Battleground, climbing to top safe zone via Standable Terrain is now Beginner (from Intermediate).

-   Central Mining Station, Scan Dash to upper level from Central Station Access is now Expert (from Advanced).

-   Command Center Access, exiting tunnel without Space Jump is now Beginner (from Intermediate).

-   Doomed Entry, Slope Jump to reach the upper level from the portal is now Beginner (from Intermediate).

-   Double Path, crossing lower path without Space Jump is now Beginner (from Intermediate).

-   Feeding Pit, method to climb to Watering Hole with just Screw Attack is now Beginner (from Intermediate).

-   Mining Plaza, climbing the room with Screw Attack is now Beginner (from Intermediate).

-   Mining Station A, reaching Front of Lore Scan from Room Center with a Bomb Jump is now Intermediate (from Advanced).

-   Mining Station B:
    - Reaching Transit Station door from room center with Screw Attack after opening the portal is now Intermediate (from Hypermode).
    - Reaching the bomb slot to open the portal with Standable Terrain and Screw Attack is now Intermediate (from Advanced).
    - Reaching the bomb slot to open the portal with Slope Jump and Space Jump is now Advanced (from Expert).

-   Portal Access, returning from Judgment Pit without Space Jump is now Beginner (from Intermediate).

-   Trial Grounds, Standable Terrain to reach the door from the portal is now Beginner (from Intermediate).

-   Catacombs, reaching the portal with Morph Ball and Reverse Air Underwater is now Advanced (from Expert).

-   Crypt, Bomb Jump to Laser Platfrom from bottom Safe Zone is now Beginner (from Intermediate).

-   Forgotten Bridge, reaching Bridge Center with Bombs and Screw Attack is now Intermediate (from Advanced).

-   Gathering Hall:
    - Reaching Transit Tunnel South/West Doors from top door with Morph Ball and Roll Jump is now Expert (from Advanced).
    - Reaching Transit Tunnel East with Spider Ball and Boost Ball is now Beginner (from Intermediate).

-   Great Bridge:
    - Slope Jumps to reach Map Station from Bottom Level and from Map Station to Upper Level are now Beginner and Intermediate (from Intermediate and Advanced, respectively).
    - Bomb Space Jump with Space Jump to reach the Translator Gate is now Advanced (from Expert).

-   Poisoned Bog, reaching Portal Chamber door with just Screw Attack is now Advanced (from Intermediate).

-   Torvus Lagoon, reaching Portal Chamber from Temple Transport Access is now Intermediate (from Advanced).

-   Training Chamber, Standable Terrain to reach Fortress Transport Access from Top of Statue and back is now Beginner (from Intermediate).

-   Venomous Pond, reaching the key from the Save Station with Screw Attack is now Beginner (from Intermediate).

-   Aerial Training Site, Screw Attack at Z-Axis from Central Hive Area West door to the portal or Temple Security Access door is now Intermediate (from Advanced).

-   Dynamo Access, crossing over the Spider Track with a Slope Jump is now Beginner (from Intermediate).

-   Hall of Combat Mastery, Instant Morph tricks to the item and Central Area Transport East and back are now Advanced (from Intermediate).

-   Hive Dynamo Access, opening Echo Gate from behind is now Beginner (from Intermediate).

-   Hive Dynamo Works:
    - Reaching the Seeker Lock Safe Zone from Hive Dynamo Access door with Terminal Fall Abuse is now Beginner (from Intermediate).
    - Reaching the Flying Ing Cache from the tunnel with Screw Attack is now Beginner (from Intermediate).
    - Reaching the Flying Ing Cache from the tunnel and back with Standable Terrain is now Intermediate (from Advanced).
    - Opening the Seeker Lock from behind is now Beginner (from Intermediate).

-   Hive Summit, Standable Terrain to reach portal inside glass area is now Beginner (from Intermediate).

-   Hive/Temple Access, reaching the upper door with Screw Attack at Z-Axis is now Beginenr (from Intermediate).

-   Transit Station, reaching the top portal with Screw Attack is now Beginner (from Intermediate).

-   Vault:
    - Terminal Fall abuse to reach Grand Abyss door from bridge portal with Space Jump is now Beginner (from Intermediate).
    - Reaching the Bomb Slot with Screw Attack from the bridge portal is now Beginner (from Intermediate).

-   Watch Station, Screw Attack at Z-Axis from Watch Station door to Sentinel's Path door is now Beginner (from Intermediate).

-   Watch Station Access, reaching the Watch Station door from the pickup with just Screw Attack is now Beginner (from Intermediate).

## [1.2.2] - 2020-06-06

-   Changed: Re-organized the tabs in the preset customization window

-   Changed: The reset map tracker menu action is now visible on non-windows platforms.

-   Fixed: Exporting ISOs with Menu Mod should now work on macOS.

## [1.2.1] - 2020-05-30

-   Added: Randovania releases now includes a packages for macOS.

## [1.2.0] - 2020-05-25

-   *Major* - Added: The text of the scan that unlocks an elevator now includes the
    elevators destination.

-   *Major* - Added: Translator gates can be configured as Unlocked: the hologram will be invisible and can be scanned
    without any translator.

-   *Major* - Added: The default in-game options can now be configured from Randovania.

-   *Major* - Added: How much ammo each beam uses to shoot uncharged, charged and charge combos is now configurable,
    along with the ammo it uses.

-   *Major* - Changed: The database now uses a new format which allows for any combination of "Or"/"And" statements.
    The Data Visualizer and Editor were both updated to take advantage of this.

-   Added: An option to connect Sky Temple Gateway directly to the credits, skipping the final bosses.

-   Added: How much energy you get for each Energy Tank is now configurable.

-   Added: The in-game Hint System has been removed. The option for it remains, but does nothing.

-   Changed: The spoiler log now lists the order in which items where placed, with their location and hints,
    instead of a detailed playthrough for completion.

-   Changed: The logbook entries that contains hints are now named after the room they're in, with the categories
    being about which kind of hint they are.
    KNOWN ISSUE: While scanning something, the categories that show up are incorrect.

-   Added: Open -> Trick Details menu entry, similar to what's available in the
    Trick Level tab when customizing a preset.

-   Added: Play -> Import game file, to load spoiler logs.

-   Added: The "Heals?" checkbox in the database editor now works.

-   Added: The permalink import dialog now shows an error message for invalid permalinks.

-   Changed: One-way elevators now have a chance of warping to credits.

-   Changed: Clarified that the item from Space Jump Guardian and Power Bomb Guardian
    must be collected for the appropriate events to be triggered.

-   Changed: In Menu Mod, the list of rooms to warp to is now sorted.

-   Changed: The export-areas command line option now outputs details about requirements for each area.

-   Internal: A human-readable copy of the database is now kept next to the database file, for easier diffs.

-   Fixed: Debug logs can no longer be enabled for non-spoiler permalinks.

-   Added: Missile Expansions have a 1/8192 chance of using Dark Missile Trooper model.

-   Fixed: Progress bar no longer goes to an indefinite status when generation fails.

-   Added: Checkbox for automatically exporting a spoiler log next to the ISO.

-   Fixed: Only the last digit of the game id is changed, instead of the full game id.

### Logic Database changes

-   Fixed: Staging Area is now correctly considered a dark world room.

-   Fixed: The Ing Cache in Dark Oasis now requires Power Bombs.

-   Fixed: Bioenergy Production correctly requires Scan Visor for connections using the racks.

-   Added: In Bioenergy Production, method of reaching the Storage C door with Space Jump and Screw Attack (Easy and above)

-   Added: In Bioenergy Production, method of reaching the Storage C door using a roll jump (Normal and above).

-   Added: In Bioenergy Production, method of reaching the Ventilation Area B door using Screw Attack without Space Jump (Normal and above).

-   Added: In Bioenergy Production, additional upper level connections using Space Jump and Screw Attack.

-   Added: In Sandcanyon, method of reaching the center platform using a roll jump and boost ball (Hard and above).

-   Changed: In Command Center Access, the wall boosts to reach the lower Central Mining Station and Command Center doors from the morph ball tunnel are now Normal difficulty (from Hard).

-   Changed: In Portal Chamber (both light and dark Torvus) , all wall boosts are now Normal difficulty (from Hard).

-   Changed: In Undertransit Two, all wall boosts are now Easy difficulty (from Hard).

-   Changed: In Temple Security Access, all wall boosts are now Normal difficulty (from Hard).

-   Changed: In Watch Station, all wall boosts are now Normal difficulty (from Hard).

-   Added: In Watch Station, a wall boost method of reaching the Watch Station Access door from the Sentinel's Path door using Spider Ball and Boost Ball (Normal and above).

-   Changed: In Service Access, methods using a wall boost to reach the Meeting Grounds door from the upper Morph Ball tunnel are now Normal difficulty (from Hard).

-   Changed: In Great Bridge, the wall boost to reach the lower Temple Access Door from the Path of Roots door is now Easy difficulty (from Hard).

-   Changed: In Transit Tunnel East, the wall boost to reach the Training Chamber door from the Catacombs door is now Easy dififculty (from Hard).

-   Changed: In Transit Tunnel South, all wall boosts are now Easy difficulty (from Hard).

-   Added: In Hall of Honored Dead, a method of obtaining the item with Power Bombs (Trivial and above).

-   Added: Many Light Ammo/Dark Ammo/Morph Ball/Charge Beam requirements.

-   Added: In Bioenergy Production, methods of reaching the item and the door to Ventilation Area B using a Bomb Space Jump and Screw Attack without Space Jump (Hypermode).

-   Fixed: Biostorage Station now requires Space Jump or Scan Visor to reach the upper level (No Tricks and above).

-   Changed: In Sand Processing, the method of reaching the item without Boost Ball requires the Bomb Space Jump trick, and no longer requires Screw Attack.

-   Added: In GFMC Compound, a method of reaching the ship item with Screw Attack (Normal and above).

-   Added: In Main Gyro Chamber, a method of reaching the bottom of the gyro area from the middle of the room with Screw Attack (Easy and above).

-   Changed: In Workers Path, Morph Ball Bomb is no longer required.

-   Changed: In Main Reactor, unlocking the gate no longer requires Space Jump, and is now Trivial difficulty (from Easy).

-   Added: In Landing Site, a method of reaching the door to Service Access using Morph Ball Bomb and a Slope Jump (Normal and above).

-   Added: Methods of climbing Central Station Access and Warrior's Walk using Screw Attack (Hard and above) and a wall boost (Hypermode).

-   Added: A method of opening the echo gate in Hive Dynamo Access from the Hive Gyro chamber side using Sonic Boom or Darkburst (Easy and above).

-   Changed: In Reliquary Grounds, the method of reaching the door to Ing Reliquary using Screw Attack is now Normal difficulty (from Hard).

-   Added: In Reliquary Grounds, a method of reaching the door to Ing Reliquary using Morph Ball Bomb and Screw Attack without Space Jump (Easy and above).

-   Added: In Phazon Pit, a method of reaching the door to Phazon Grounds using a roll jump and boost ball (Hard and above).

-   Changed: Climbing Hall of Stairs with Space Jump is now Trivial difficulty (from Easy).

-   Added: In Transport Center, a method of reaching the elevator door from the portal using Screw Attack without Space Jump (Trivial and above).

-   Added: In Mining Station A, a method to reach the Temple Access door using Screw Attack (Trivial and above).

-   Added: In Gathering Hall, a method to reach the Transit Tunnel South from the Gathering Access door using Space Jump (Easy and above).

-   Added: In Industrial Site, a method of opening the Industrial Site gate from the wrong side using a missile (Trivial and above).

-   Fixed: Removing the Aerial Training Site barrier requires Scan Visor.



## [1.1.1] - 2020-03-11

-   Added: The preset summary now includes if menu mod is enabled.

-   Fixed: The cursor no longer snaps to the end on all changes, in the permalink
    input field.

-   Fixed: "Starting Items" is now properly implemented in the preset summary.

-   Changed: "Custom Items" is now "Item Pool" in the preset summary, and lists all
    deviations from the standard item pool.

## [1.1.0] - 2020-03-10

-   Added: The pickup notice for a locked expansion is more clear of what's going on.

-   Added: The "Save ISO" dialog now remembers the last output directory used.

-   Added: A copy of the game file is automatically saved to
    `%LOCALAPPDATA%\Randovania\game_history` whenever a game is generated. There's no
    interface in Randovania to view this history.

-   Changed: The "Save Spoiler" button now provides a default name for the game file.

-   Changed: Shortened permalinks with customized starting locations.

-   Changed: Preset are now exported to `.rdvpreset` files, to avoid Discord truncating the
    file names.

-   Fixed: When changing a preset name, the cursor no longer moves to end after any change.

### Logic Database changes

-   Fixed: The pickup in Undertransit One now requires Power Bombs, to avoid soft locks.

-   Fixed: The second Portal Chamber is now correctly considered a Dark Torvus Bog room.

## [1.0.0] - 2020-02-09

-   *Major* - Added: Support for multiple presets of options, as well as saving your own presets.

-   *Major* - Changed: The user experience for creating a new game has been changed completely.

-   Added: Three new methods of shuffling elevators: *Two-way, unchecked*, *One-way, elevator room*
    and *One-way, anywhere*. The elevators tab has more details of how these work.

-   Added: Add a setting for how strict the damage requirements are.

-   Added: It's now possible to exclude locations from having any progression on them.

-   Added: You can choose an arbitrary number of locations to choose randomly from for starting location.

-   Changed: A Luminoth Lore scan is less likely to have hints for what was already accessible
    when that scan was found.

-   Changed: Power Bombs and Progressive Grapple are now slightly more likely to appear earlier.

-   Changed: The hints randomly assigned at the end of generation are less likely to be repeats.

-   Changed: Loading a new game will automatically clear any existing one.

-   Changed: Minimal Checking now also checks of Dark Agon Temple Keys and Dark Torvus Temple Keys.

-   Removed: The Progressive Launcher has been removed.

-   Removed: The settings for fixing the translator gates have been removed for now, to be re-added
    on a future "Advanced" tab.

-   Removed: The create-permalink command line argument has been removed.

### Logic Database changes

-   Fixed: Spider Guardian fight now requires Dynamo Works Quads Gone to be triggered.

-   Fixed: Boost Guardian now properly requires Bombs.

-   Added: Escaping Dark Torvus Arena with a BSJ, for Normal. (See #581).

-   Added: Activating the Industrial Site gate backwards, using charged Annihilator Beam, for Trivial. (See #582).

## [0.29.1] - 2019-10-01

-   Fixed: Fix AttributeError preventing major/minor randomization from working.

-   Fixed: Seeds where no progression is needed to finish should no longer fail to generate.

## [0.29.0] - 2019-10-01

-   *Major* - There is now an option for a major/minor split randomization mode, in which expansions and
    non-expansion items are shuffled separately.

-   *Major* - Changed: Item hints and Sky Temple Key hints now distinguish between the light and dark worlds.
    For example, the room in which Quadraxis resides will be shown as "Ing Hive - Hive Temple" rather than
    "Sanctuary Fortress - Hive Temple".

-   *Major* - Added: the "Invisible Objects" trick in places where a visor would otherwise be used to be able to see
    something (such as an invisible platform).

-   *Major* - Added: Title screen now shows a three-word representation of the seed hash.

-   Added: As an experimental feature, it is now possible to shuffle Power Beam, Charge Beam, Scan Visor and Morph Ball.
    These items use Energy Transfer Module model in game.

-   Added: You can now place a pickup that temporarily gives Cannon Ball when collected. It uses Boost Ball's model.

-   Changed: Some item categories were given clearer names:
    - Dark Agon Keys, Dark Torvus Keys, and Ing Hive Keys are now referred to as "red Temple Keys" instead of
    "Temple Keys".
    - Items that aren't keys or expansions are collectively referred to as "major upgrades" instead of "major items".
    - Red Temple Keys and Sky Temple Keys are now collectively referred to as "Dark Temple Keys" instead of "keys".

-   Fixed: "Beam combos" are now called "charge combos".

-   Changed: The hints acquired from keybearer corpses now clarify that the item is the one contained in a Flying
    Ing Cache.

-   Changed: Each hint for the items guarded by Amorbis, Chykka, and Quadraxis now contains the corresponding
    Guardian's name.

-   Changed: The hint for the vanilla Light Suit location now has special text.

-   Changed: Item names in hints are now colored orange instead of red.

-   Changed: Some hints were added, some removed, and some modified.

-   Changed: Item scans were slightly edited.

-   Changed: The Sky Temple Key hints no longer use ordinal numbers.

-   Added: The seed hash is shown in Randovania's GUI after patching is done.

-   Changed: Generation will now be retried more times before giving up.

-   Changed: Joke hints are now used at most once each when placing hints.

-   Changed: The generator is now more likely to fill the worlds evenly.

-   Fixed: Added proper default nodes for rooms that were missing one, allowing those rooms to be selected as the
    starting room.

-   Fixed: Minimal Checking now correctly handles progressive suit and grapple.

-   Fixed: Config files with invalid JSON are now correctly dealt with.

-   Changed: Improved the performance of the resolver considerably.

-   Added: In the data visualizer, the damage requirements now have more descriptive names.

-   Added: In the data visualizer, requirements are now described with simpler to understand terms.

-   Changed: Windows releases are now created with PyInstaller 3.5.

-   Changed: The generator is now more likely to fill the worlds evenly.

### Logic Database changes

-   Changed: All NTSC-specific tricks are now in logic. These are always in logic, since the fixes from other versions
    are patched out.

-   Changed: Screw Attacking without Space Jump Boots in Hive Temple is no longer required on No Tricks.

-   Changed: In Hive Temple, scan dashing to the door to Temple Security Access is now Hypermode difficulty,
    from Hard and above.

-   Changed: The method to get the Main Research item with only Spider Ball was removed.

-   Fixed: Using charged Light Beam shots to get the item in Hazing Cliff now requires 5 or more Light Ammo.

-   Added: Method to open the gate in Main Reactor with Space Jump Boots and Screw Attack.

-   Changed: Opening the barrier in Crypt with Screw Attack is now always Easy and above.

-   Added: Method to climb to the door to Crypt Tunnel in Crypt via a Bomb Space Jump (Normal and above).

-   Added: Method to open Seeker Launcher blast shields with four missiles, Seeker Launcher, and Screw Attack (Easy
    and above). Underwater, the trick Air Underwater is also required, and the difficulty is Normal and above.

-   Fixed: Dark world damage during the Quadraxis fight is now correctly calculated.

-   Fixed: Requirements for crossing Sacred Path were added.

-   Added: Method to cross gap in the upper level of Command Center using Screw Attack without Space Jump Boots
    (Trivial and above).

-   Added: In Central Mining Station, a method to get to upper door to Command Center Access using a
    Bomb Space Jump (Easy and above) and another using Space Jump Boots and Screw Attack (Easy and above).

-   Added: Methods to climb Mining Plaza using the Morph Ball Bomb (Trivial and above) and using Screw Attack
    without Space Jump Boots (Easy and above).

-   Changed: In Forgotten Bridge, the difficulty of scan dashing to the door to Abandoned Worksite or the portal to
    Dark Forgotten Bridge was lowered to Easy, from Normal.

-   Added: In Forgotten Bridge, a method to get to the door to Grove Access from the portal to Dark Forgotten Bridge
    using only Screw Attack (Easy and above).

-   Added: In Forgotten Bridge, a method to get to the door to Abandoned Worksite via a roll jump (Easy and above).

-   Added: In Forgotten Bridge, a method to get to the bridge center from the door to Grove Access via a scan dash
    (Easy and above).

-   Added: In Hydrodynamo Station, a method to get from the room's top to the door to Save Station B with Screw Attack
    without Space Jump Boots (Trivial and above).

-   Changed: Climbing Hydrodynamo Station with only Gravity Boost and before all three locks are unlocked is now
    Trivial difficulty (from No Tricks).

-   Changed: Getting to the three doors in the middle section of Hydrodynamo Station using Air Underwater is now
    Normal difficulty (from Hard).

-   Fixed: A method to get the item in the Sunburst location by abusing terminal fall now has a damage requirement.

-   Added: A method to get to the turret in Sanctuary Entrance with only Space Jump Boots and Screw Attack, even
    after the bridge is destroyed.

-   Fixed: Lowering the portal barrier in Hive Dynamo Works now requires five missiles.

-   Added: Methods to cross Hive Dynamo Works using a roll jump (Easy and above) and using Space Jump Boots and
    Screw Attack (No Tricks).

-   Added: In Hive Dynamo Works, a method to cross the gap from the door to Hive Dynamo Access by abusing terminal
    fall (Easy and above).

-   Changed: In Hive Dynamo Works, returning from the Flying Ing Cache location using Space Jump Boots and
    Screw Attack is now Trivial difficulty (from Easy).

-   Added: Method to cross Watch Station Access from the door to Main Gyro Chamber using a Bomb Space Jump and
    Screw Attack without Space Jump Boots (Normal and above).

-   Added: In Watch Station Access, method to get from the scan post to the door to Watch Station by bomb jumping
    (Trivial and above) and by using Screw Attack without Space Jump Boots (Easy and above).

-   Fixed: The instant morph into the Morph Ball tunnel in Hall of Honored Dead now lists the Instant Morph trick.

-   Added: Method to get into the Morph Ball tunnel in Hall of Honored Dead using Space Jump Boots and Screw Attack
    (Easy and above).

-   Added: In Phazon Site, methods to get to the door to Bitter Well and to remove the barrier using Screw Attack
    without Space Jump Boots (both Easy difficulty).

-   Changed: The method to go over the Training Chamber statue from the back using Boost Ball and Spider Ball is
    now Normal difficulty (from Hard).

-   Added: In Phazon Site, a method to get to the door to Bitter Well by bomb jumping (Trivial and above).

-   Added: Many connections in Sacrificial Chamber.

-   Added: A method to get to the door to Fortress Transport Access from the top of the statue in Training Chamber
    using only Space Jump Boots (Easy and above). Morph Ball is also required if the statue hasn't been moved.

-   Added: A method to get to the doors to Transit Tunnel West/East in Training Chamber using Air Underwater (Normal
    and above).

-   Fixed: The method to get to the top of the Training Chamber statue using Gravity Boost and Spider Ball now lists
    the Instant Morph trick.

-   Added: In Training Chamber, a method of getting to the top of the statue from the door to Fortress Transport Access
    using just Space Jump Boots (Easy and above).

-   Added: Many connections in Windchamber Gateway.

-   Added: Method to get from the Kinetic Orb Cannon to the door to Transit Tunnel West via Grapple Beam in
    Gathering Hall.

-   Fixed: The slope jump in Abandoned Base now has a damage requirement.

-   Added: Method of getting the Temple Assembly Site item with Screw Attack and without Space Jump Boots.

-   Changed: The slope jump to get to the item in Temple Assembly Site is now Normal difficulty (from Hard).

-   Fixed: Requirements for crossing Dynamo Access were added.

-   Added: In Landing Site, method of reaching the door to Service Access from the Save Station using Space Jump and
    Screw Attack (No Tricks and above).

-   Fixed: The Culling Chamber item now has a damage requirement.

-   Changed: The trick to shoot the Seeker targets in Hive Dynamo Works from the wrong side is now Easy (from Trivial).

-   Fixed: The Watch Station Access roll jump now has a damage requirement.

-   Changed: The Watch Station Access roll jump is now Normal (from Easy).

-   Fixed: Added missing Space Jump Boots requirement for a Bomb Space Jump in Mining Station B.

-   Added: Method to unblock the portal in Mining Station B without Scan Visor (Normal and above).

-   Added: Method to get to the Darkburst location in Mining Station B with just Space Jump Boots and Screw Attack,
    and without using slope jumps or bomb space jumps (Hypermode difficulty).

-   Added: Method to manipulate Power Bomb Guardian into opening the Power Bomb Blast Shield on the door to
    Undertemple Access, using Boost Ball (Normal and above).

-   Fixed: The method to open the Hydrodynamo Station Seeker door using Screw Attack without Seeker Launcher now
    requires Gravity Boost to not have been collected.

-   Added: Method to get to the portal in Mining Station B with Space Jump Boots and Screw Attack (Trivial and above).

-   Fixed: Transport A Access, Collapsed Tunnel, Dynamo Chamber, Trooper Security Station, Mining Station Access, and
    Portal Access A now correctly require Morph Ball.

-   Fixed: Elevator rooms with missing Scan Visor requirements now have them.

-   Fixed: Removed erroneously added method to cross Sanctuary Entrance with Screw Attack without Space Jump Boots.

-   Fixed: Going through Sacred Bridge on No Tricks now requires Scan Visor and Morph Ball when coming from GFMC
    Compound.

-   Added: Method to skip Scan Visor and Morph Ball using Space Jump Boots in Sacred Bridge, when coming from GFMC
    Compound (Easy and above).

-   Fixed: Added Scan Visor requirement in Temple Transport Access (Sanctuary).

-   Changed: Connections in Venomous Pond were redone.

-   Changed: Getting to the door to Dark Transit Station in Trial Grounds with no items is now Hard difficulty, from
    Easy.

-   Added: Methods to get to the door to Dark Transit Station in Trial Grounds with Screw Attack without Space Jump
    Boots (Easy and above) and with a Bomb Space Jump (Normal and above).

-   Fixed: Added missing requirements for the Dark Samus 3 and 4 fight.

-   Changed: Fighting Dark Samus 2 with only Echo Visor is now Trivial difficulty, from Easy.

-   Fixed: Power Bomb doors now require Morph Ball, and Super Missile doors now require Power Beam and Charge Beam.

-   Added: Method to destroy the second web in Hive Tunnel when going through the room backwards using Sonic Boom
    (Easy and above).

## [0.28.1] - 2019-06-14

-   Fixed: Resetting settings would leave the launchers' configuration in an invalid state.

## [0.28.0] - 2019-06-12

-   *Major* - Changed: The resolver now keeps track of current energy during resolution.
    This ensures you'll always have enough Energy Tanks for trips to Dark Aether.

-   *Major* - Added: Scanning a keybearer corpse provides a hint of what is in the matching Flying
    Ing Cache.

-   Added: The tracker now persists the current state.

-   Added: Some generation failures are now automatically retried, using the same permalink.

-   Added: Buttons to see what a difficulty unlocks that doesn't involve tricks at all.

-   Changed: Increased Hint Scan value for logic to the intended value from the previous
    change.

-   Changed: There's no more hints with joke locations.

-   Changed: The lore hint in Mining Station A is now able to be scanned from the room center.

-   Added: A warning is now displayed when trying to disable validation.

-   Fixed: Seeker Missile's included missiles now respect the "needs Missile Launcher"
    option.

-   Changed: Progressive Launcher is now disabled by default.

-   Fixed: Clicking the connection's link in the Data Visualizer should now always work.

-   Changed: Hint Locations page now has a more usable UI.

-   Changed: On No Tricks, the logic will ensure that you can get Missiles, Seeker Launcher, and either
    Grapple Beam or both Space Jump Boots and Screw Attack before fighting Chykka.

-   Added: Methods to cross Workers Path with Screw Attack.

## [0.27.1] - 2019-05-30

-   Fixed: Specific trick levels are now persisted correctly across multiple sessions.

## [0.27.0] - 2019-05-28

-   *Major* - Changed: Optimized the seed generation step. It should now take roughly
    half as long or even faster.

-   *Major* - Added: It's now possible to configure the difficulty on a per-trick basis.

-   *Major* - Added: It's now possible to check where a certain trick is used on each
    difficulty.

-   Added: Hint Scans are valued more by the logic, making Translators more likely.

-   Changed: Joke item and locations now have a `(?)` added to make then slightly more
    obvious they're not serious.

-   Changed: Average ammo provided per expansion is now shown with more precision.

-   Added: `randovania echoes database list-dangerous-usage` command to list all
    paths that require a resource to not be collected.

-   Added: Methods to get to Sunburst location by reaching the platform with the cannon
    with a scan dash (Normal and above) or with just Space Jump Boots (Easy and above).

-   Added: Method to leave and enter the arena in Agon Temple with only Space Jump Boots
    (Trivial and above to enter; Easy and above to leave).

-   Added: Method to get to Darkburst location in Mining Station B via a Bomb Space Jump
    and without Screw Attack (Easy and above).

-   Fixed: In Hydrodynamo Station, going from the door to Hydrodynamo Shaft to the door to
    Save Station B now always requires all three locks in Hydrodynamo Station to be unlocked.

-   Added: Method to cross Phazon Pit using a Bomb Space Jump (Easy and above).

-   Added: Method to open the Seeker door in Hydrodynamo Station without the Seeker Launcher,
    using Screw Attack and one missile (Hard and Above).

-   Changed: The Ing Windchamber puzzle now only requires four missiles instead of five.

-   Changed: The cannon in Sanctuary Temple Access now only requires four missiles to
    activate instead of five.

-   Changed: Sanctuary Temple Access now requires a way to defeat the Quad to get through.

-   Added: Support for damage requirements without exactly one damage reduction item.

-   Changed: Seed validation should run faster and with fewer errors now.

-   Added: Another joke hint.

-   Changed: Updated credits.

-   Fixed: Crossing Sanctuary Entrance via the Spider Ball Track now requires Boost Ball.

-   Added: Method to cross Sanctuary Entrance with Screw Attack and without Space Jump Boots
    (Trivial and above).

-   Added: Method to cross Sanctuary Entrance, from the door to Power Junction to the door to
    Temple Transport Access, with Spider Ball and Power Bombs (Easy and above).

-   Fixed: The method to get the Sanctuary Entrance item without Spider Ball now requires
    Spider Guardian to not have been defeated.

-   Added: Method to get to and use the Vigilance Class Turret in Sanctuary Entrance using
    Space Jump Boots, Screw Attack, and Spider Ball. Spider Ball isn't required if Spider
    Guardian hasn't been defeated.

-   Fixed: In Sanctuary Entrance, going up the Spider Ball Track near the lore scan via the
    intended method now requires Boost Ball and the Morph Ball Bomb.

-   Added: Methods to go up the Spider Ball Track near the lore scan in Sanctuary Entrance
    with Spider Ball and only one of the following items:
    - Morph Ball Bomb (Trivial and above);
    - Boost Ball (Trivial and above);
    - Space Jump Boots (Easy and above).

-   Changed: In Sanctuary Temple, getting to the door to Controller Access via scan dashing
    is now Hard and above, from Normal and above.

-   Added: A tab with all change logs.

## [0.26.3] - 2019-05-10

-   Changed: Tracker now raises an error if the current configuration is unsupported.

-   Fixed: Tracker no longer shows an error when opening.

## [0.26.2] - 2019-05-07

-   Fixed: An empty box no longer shows up when starting a game with no
    extra starting items.

-   Fixed: A potential crash involving HUD Memos when a game is randomized
    multiple times.


## [0.26.1] - 2019-05-05

-   Fixed: The in-app changelog and new version checker now works again.

-   Fixed: Patching with HUD text on and using expansions locked by major item now works.

-   Changed: Missile target default is now 175, since Seeker Launcher now defaults to
    giving 5 missiles.


## [0.26.0] - 2019-05-05

-   **MAJOR** - Added: Option to require Missile Launcher and main Power Bombs for the
    respective expansions to work.

-   **MAJOR** - Added: Option to change which translator each translator gate in the
    game needs, including choosing a random one.

-   **MAJOR** - Added: Luminoth Lore scans now includes hints for where major items
    are located, as well as what the Temple Guardians bosses drop and vanilla Light Suit.

-   Added: Welcome tab, with instructions on how to use Randovania.

-   Added: Option to specify how many items Randovania will randomly place on your
    starting inventory.

-   Added: Option to change how much damage you take from Dark Aether when using
    Varia Suit and Dark Suit.

-   Added: Progressive Launcher: a progression between Missile Launcher and Seeker Launcher.

-   Changed: Logic considers the Translator Gates in GFMC Compound and Torvus Temple
    to be up from the start, preventing potential softlocks.

-   Changed: Escaping Main Hydrochamber after the Alpha Blogg with a Roll Jump is
    now Hard and above, from Easy and above.

-   Changed: The no-Boost return method in Dark Arena Tunnel is now Normal and above only.

-   Changed: The Slope Jump method in Great Bridge for Abandoned Worksite is now Hard
    and above, from Normal.

-   Changed: Crossing the statue in Training Chamber before it's moved with Boost and
    Spider is now Hard and above, from Hypermode.

-   Added: Option to disable the Sky Temple Key hints or to hide the Area name.

-   Changed: The location in the Sky Temple Key hint is now colored.

-   Changed: There can now be a total of 99 of any single Major Item, up from 9.

-   Changed: Improved elevator room names. There's now a short and clear name for all
    elevators.

-   Changed: The changed room names now apply for when elevators are vanilla as well.

-   Fixed: Going from randomized elevators to vanilla elevators no longer requires a
    clean unpack.

-   Added: `randovania echoes database list-resource-usage` now supports all types of
    resources.

-   Added: `list-resource-usage` and `list-difficulty-usage` now has the `--print-only-area`
    argument.

-   Changed: Areas with names starting with !! are now hidden in the Data Visualizer.

-   Added: Docks and Elevators now have usable links in the Data Visualizer. These links
    brings you to the matching node.

-   Added: The message when collecting the item in Mining Station B now displays when in
    the wrong layer.

-   Added: A warning now shows when going on top of the ship in GFMC Compound before
    beating Jump Guardian.

## [0.25.0] - 2019-03-24

-   Changed: Reworked requirements for getting the Missile in Crossroads from the doors. You can:
    - On Normal and above, with Boost, Bombs, Space Jump and Screw Attack
    - On Hard and above, with Bombs, Space Jump and Screw Attack
    - On Hypermode, with Bombs and Space Jump

-   Changed: Logic requirements for Dark Samus 2 fight are now the following:
    - On all trick levels, Dark Visor
    - On Easy and above, Echo Visor
    - On Normal and above, no items

-   Changed: The Slope Jump in Temple Assembly Site is now Hard and above, from Normal and above.

-   Changed: All occurrences of Wall Boost are now locked behind Hard or above.

-   Added: Added method to get the Power Bomb in Sanctuary Entrance with just Space Jump
    and Screw Attack. (See [#29](https://github.com/randovania/randovania/issues/29))

-   Added: Added method to cross Dark Arena Tunnel in the other direction without Boost.
    (See [#47](https://github.com/randovania/randovania/issues/47))

-   Added: Basic support for running Randovania on non-Windows platforms.

-   Added: You can now create Generic Nodes in the Data Editor.

-   Changed: Drop down selection of resources are now sorted in the Data Editor.

-   Changed: Shareable hash is now based only on the game modifications part of the seed log.

-   Fixed: Python wheel wasn't including required files due to mising \_\_init__.py

-   Fixed: error when shuffling more than 2 copies of any Major Item

-   Fixed: permalinks were using the the ammo id instead of the configured

## [0.24.1] - 2019-03-22

-    **MAJOR**: New configuration GUI for Major Items:
     - For each item, you can now choose between:
        - You start with it
        - It's in the vanilla location
        - It's shuffled and how many copies there are
        - It's missing
     - Configure how much beam ammo Light Beam, Dark Beam and Annihilator Beam gives when picked.
        - The same for Seeker Launcher and missiles.

-    **MAJOR**: New configuration GUI for Ammo:
     - For each ammo type, you choose a target total count and how many pickups there will be.

        Randovania will ensure if you collect every single pickup and every major item that gives
        that ammo, you'll have the target total count.

-    **MAJOR**: Added progressive items. These items gives different items when you collect then,
        based on how many you've already collected. There are two:
     - Progressive Suit: Gives Dark Suit and then Light Suit.
     - Progressive Grapple: Gives Grapple Beam and then Screw Attack.

-    **MAJOR**: Add option to split the Beam Ammo Expansion into a Dark Ammo Expansion and
        Light Ammo Expansion.

        By default there's 10 of each, with less missiles instead.


-    **MAJOR**: Improvements for accessibility:
     - All translator gates are now colored with the correct translator gate color they need.
     - Translators you have now show up under "Visors" in the inventory menu.
     - An option to start the game with all maps open, as if you used all map stations.
     - An option to add pickup markers on the map, that identifies where items are and if
        you've collected them already.
     - When elevators are randomized, the room name in the map now says where that elevator goes.
     - Changed the model for the Translator pickups: now the translator color is very prominent and easy to identify.

-    Added: Option to choose where you start the game

-    Added: Option to hide what items are, going from just changing the model, to including the
    scan and even the pickup text.

     You can choose to replace the model with ETM or with a random other item, for even more troll.

-    Added: Configure how many count of how many Sky Temple Keys you need to finish the game

-    Changed: Choosing "All Guardians" only 3 keys now

-    Changed: Timeout for generating a seed is now 5 minutes, up from 2.

0.24.0 was a beta only version.

## [0.23.0] - 2019-02-10

-   Added: New option to enable the "Warp to Start" feature.
-   Added: A "What's new" popup is displayed when launching a new version for the first time.
-   Fixed: changed text in Logic Settings to mention there _are_ hints for Sky Temple Keys.
-   Changed: Updated Claris' Randomizer, for the following fixes:
    -   Added the ability to warp to the starting room from save stations (-t).
    -   Major bug fix: The game will no longer immediately crash when not playing with Menu Mod.

## [0.22.0] - 2019-02-06

-   Changed: "Faster credits" and "Skip item acquisitions popups" are no longer included in permalinks.
-   Changed: Updated Claris' Randomizer, for the following fixes:
    -   Fixed an issue with two of the Sky Temple Key hints being accidentally switched.
    -   FrontEnd editing now works properly for PAL and Japanese versions.
    -   Attract video removal is now integrated directly into the Randomizer.
    -   Getting the Torvus Energy Controller item will no longer block you from getting the Torvus Temple item.

## [0.21.0] - 2019-01-31

-   **Major**: now using Claris' Randomizer version 4.0. See [Changelog](https://pastebin.com/HdK9jdps).

-   Added: Randovania now changes the game id to G2ME0R, ensuring it has different saves.
-   Added: Game name is now changed to 'Metroid Prime 2: Randomizer - SEEDHASH'. Seed hash is a 8 letter/number
      combination that identifies the seed being played.
-   Changed: the ISO name now uses the seed hash instead of the permalink. This avoids issues with the permalink containing /
-   Changed: Removed Agon Temple door lock after fighting Bomb Guardian, since this has been fixed in the Randomizer.
-   Fixed: Selecting an non-existent directory for Output Directory had inconsistent results

## [0.20.2] - 2019-01-26

-   Fixed: changed release zip to not use BZIP2. This fixes the native windows zip client being unable to extract.

0.20.1 was skipped due to technical issues.

## [0.20.0] - 2019-01-13

-   Added: an icon! Thanks to Dyceron for the icon.
-   Added: a simple Tracker to allow knowing where you can go with a given item state
-   Changed: Don't consider that Seeker Launcher give missiles for logic, so it's never
      considered a missile source.

## [0.19.1] - 2019-01-06

-   Fixed: Hydrodynamo Station's Door to Training Access now correctly needs Seekers
-   Added: New alternatives with tricks to get the pickup in Mining Plaza A.
-   Added: Trick to cross the Mining Plaza A backwards while it's closed.
-   Changed: Added a chance for Temple Keys not being always placed last.
-   Changed: Light Suit now has a decreased chance of being placed early.

0.19.0 was skipped due to technical issues.

## [0.18.0] - 2019-01-02

-   Added: Editor for Randovania's database. This allows for modifications and contributions to be made easily.
      There's currently no way to use the modified database directly.
-   Added: Options to place the Sky Temple Keys on Guardians + Sub-Guardians or just on Guardians.
-   Changed: Removed Space Jump method from Training Chamber.
-   Changed: Added Power Bomb as option for pickup in Hive Chamber B.
-   Changed: Shortened Permalinks when pickup quantities aren't customized.
-   Added: Permalinks now include the database version they were created for.
-   Fixed: Logic mistake in item distribution that made some impossible seeds.
-   Changed: For now, don't consider Chykka a "can only do once" event, since Floaty is not used.
-   Fixed: Permalinks now properly ignore the Energy Transfer Module.

## [0.17.2] - 2018-12-27

-   Fixed: 'Clear loaded game' now properly does its job.
-   Changed: Add an error message to capture potential Randomizer failures.
-   Changed: Improved README.

## [0.17.1] - 2018-12-24

-   Fixed: stray tooltips in GUI elements were removed.
-   Fixed: multiple typos in GUI elements.

## [0.17.0] - 2018-12-23

-   New: Reorganized GUI!
    -   Seed Details and Data Visualizer are now different windows opened via the menu bar.
    -   There are now three tabs: ROM Settings, Logic Settings and Item Quantities.
-   New: Option to disable generating an spoiler.
-   New: All options can now be exported and imported via a permalink.
-   Changed: Renamed "Logic" to "Trick Level" and "No Glitches" to "No Tricks". Appropriate labels in the GUI and files
    changed to match.
-   Internal: no longer using the py.path and dataset libraries

## [0.16.2] - 2018-12-01

-   Fixed: adding multiples of an item now works properly.

## [0.16.1] - 2018-11-25

-   Fixed: pressing the Reset button in the Item Quantity works properly.
-   Fixed: hiding help in Layout Generation will no longer hide the item names in Item Quantity.

## [0.16.0] - 2018-11-20

-   Updated item distribution: seeds are now less likely to have all items in the beginning, and some items less likely to appear in vanilla locations.
-   Item Mode (Standard/Major Items) removed for now.

## [0.15.0] - 2018-10-27

-   Added a timeout of 2 minutes to seed generation.
-   Added two new difficulties:
    -   Trivial: An expansion of No Glitches, where no tricks are used but some clever abuse of room layouts are used.
    -   Hypermode: The highest difficulty tricks, mostly including ways to skip Space Jump, are now exclusive to this difficulty.
-   Removed Controller Reset tricks. This trick doesn't work with Nintendont. This will return later as an additional configuration.

## [0.14.0] - 2018-10-07

-   **Major**: Added support for randomizing elevators.
-   Fixed spin boxes for item quantities changing while user scrolled the window.
    It is now needed to click on them before using the mouse wheel to change their values.
-   Fixed some texts being truncated in the Layout Generation window.
-   Fixed generation failing when adding multiple of some items.
-   Added links to where to find the Menu Mod.
-   Changed the order of some fields in the Seed Log.

## [0.13.2] - 2018-06-28

-   Fixed logic missing Amber Translator being required to pass by Path of Eyes.

## [0.13.1] - 2018-06-27

-   Fixed logic errors due to inability to reload Main Reactor after defeating Dark Samus 1.
-   Added prefix when loading resources based on type, improving logs and Data Visualizer.

## [0.13.0] - 2018-06-26

-   Added new logic: "Minimal Validation". This logic only checks if Dark Visor, Light Suit and Screw Attack won't lock each other.
-   Added option to include the Claris' Menu Mod to the ISO.
-   Added option to control how many of each item is added to the game.

## [0.12.0] - 2018-09-23

-   Improved GUI usability
-   Fixed Workers Path not requiring Cobalt Translator to enter

## [0.11.0] - 2018-07-30

-   Randovania should no longe create invalid ISOs when the game files are bigger than the maximum ISO size: an error is properly reported in that case.
-   When exporting a Metroid Prime 2: Echoes ISO if the maximum size is reached there's is now an automatic attempt to fix the issue by running Claris' "Disable Echoes Attract Videos" tool from the Menu Mod.
-   The layout log is automatically added to the game's files when randomizing.
-   Simplified ISO patching: by default, Randovania now asks for an input ISO and an output path and does everything else automatically.

## [0.10.0] - 2018-07-15

-   This release includes the capability to generate layouts from scratch and these to the game, skipping the entire searching step!

## [0.9.2] - 2018-07-10

-   Added: After killing Bomb Guardian, collecting the pickup from Agon Energy Controller is necessary to unlock the Agon Temple door to Temple Access.
-   Added a version check. Once a day, the application will check GitHub if there's a new version.
-   Preview feature: option to create item layouts, instead of searching for seeds. This is much more CPU friendly and faster than searching for seeds, but is currently experimental: generation is prone to errors and items concentrated in early locations. To use, open with randovania.exe gui --preview from a terminal. Even though there are many configuration options, only the Item Loss makes any difference.

## [0.9.1] - 2018-07-21

-   Fixed the Ing Cache in Accursed Lake didn't need Dark Visor.

## [0.9.0] - 2018-05-31

-   Added a fully featured GUI.

## [0.8.2] - 2017-10-19

-   Stupid mistake.

## [0.8.1] - 2017-10-19

-   Fix previous release.

## [0.8.0] - 2017-10-19

-   Save preferences.
-   Added Claris Randomizer to the binary release.

## [0.7.1] - 2017-10-17

-   Fixed the interactive .bat

## [0.7.0] - 2017-10-14

-   Added an interactive shell.
-   Releases now include the README.

## [0.5.0] - 2017-10-10

-   Releases now include standalone windows binaries
