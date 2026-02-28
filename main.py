def show_help():
    print('Commands:')
    print('  look  - reprint the current scene')
    print('  go <direction>')
    print('  take <symbol>')
    print('  drop <symbol>')
    print('  inventory')
    print('  help  - show commands')
    print('  quit  - exit the game')


def describe_scene(scenes, scene_name):
    scene = scenes[scene_name]
    print()
    print(scene['title'])
    print(scene['desc'])

    if scene['items']:
        print('You see:', ', '.join(scene['items']))

    exits = ', '.join(scene['exits'].keys())
    print('Exits:', exits)


def main():
    scenes = {
        'veil_garden': {
            'title': 'The Veil Garden',
            'desc': 'Silver reeds sway in a wind you cannot feel. A path shimmers ahead.',
            'exits':{
                'east': 'mirror_hall',
                'south': 'ink_lake'},
            'items': ['moth_token']
        },
        'mirror_hall': {
            'title': 'The Mirror Hall',
            'desc': 'Reflections lag behind you by half a breath.',
            'exits':{
                'west': 'veil_garden',
                'north': 'threshold'},
            'items': ['gold_locket']
        },
        'ink_lake': {
            'title': 'The Ink Lake',
            'desc': 'Dark water holds constellations like spilled dye. Something glints near the shore.',
            'exits': {
                'north': 'veil_garden'
            },
            'items': ['key_sigel']
        },
        'threshold': {
            'title': 'The Threshold',
            'desc': 'A pale door stands in a frame of bone-white light. This is the way out.',
            'exits': {},
            'items': []
        }
    }

    current_scene = 'veil_garden'
    inventory = []
    threshold_unlocked = False

    print('Dreamwalker')
    print("Type 'help' for commands.")
    describe_scene(scenes, current_scene)

    while True:
        command = input('\n> ').strip().lower()

        if command == 'quit':
            print('You let the dream fade.')
            break

        elif command == 'help':
            show_help()

        elif command == 'look':
            describe_scene(scenes, current_scene)
        
        elif command == 'inventory':
            if inventory:
                print('Inventory:', ', '.join(inventory))
            else:
                print('Inventory is empty.')

        elif command.startswith('go'):
            direction = command[3:]
            exits = scenes[current_scene]['exits']

            if direction not in exits:
                print("You can't go that way.")
                continue

            next_scene = exits[direction]

            if next_scene == 'threshold' and not threshold_unlocked:
                print('The threshold is sealed. A symbol-key is required.')
                continue

            current_scene = next_scene
            describe_scene(scenes, current_scene)

            if current_scene == 'threshold':
                print()
                print('The door opens. The dream releases you.')
                print('You win.')
                break

        elif command.startswith('take'):
            item = command[5:]
            scene_items = scenes[current_scene]['items']

            if item in scene_items:
                scene_items.remove(item)
                inventory.append(item)
                print(f'You take the {item}.')

                if item == 'key_sigel':
                    threshold_unlocked = True
                    print('You feel a surge of power. The threshold is now unlocked.')
            else:
                print(f"That symbol isn't here.")

        elif command.startswith('drop'):
            item = command[5:]

            if item in inventory:
                inventory.remove(item)
                scenes[current_scene]['items'].append(item)
                print(f'You drop the {item}.')
            else:
                print(f"You don't have that symbol.")

        else:
            print("I don't understand that command. Type 'help'.")


if __name__ == '__main__':
    main()