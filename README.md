# Tetris

The second assignment is to implement [Tetris](https://en.wikipedia.org/wiki/Tetris) in Python. You will not have to do this from the ground up, we provide a [framework](./framework.py) that takes over some workload. [A framework](https://en.wikipedia.org/wiki/Software_framework) in computer science is a structured helper and will provide functionality you can use (e.g. render the game). Your job is to use this framework to implement the game. You have to do your coding in the [tetris.py](./tetris.py) file.

## Setup

For this assignment you will need to install the python library [pygame](https://www.pygame.org/docs/). First you will need to install [pip](https://pypi.org/project/pip/) and then set up a [virtual environment](https://packaging.python.org/en/latest/tutorials/installing-packages/#creating-virtual-environments) (venv). Watch [this video](https://www.youtube.com/watch?v=GZbeL5AcTgw) with instruction on how to set up a virtual environment with [VSCode](https://code.visualstudio.com/) or follow these steps using a terminal:

1. Switch in the command-line/terminal to your project's root folder …`\a2`
2. Create a virtual environment (venv). Do so with the command `python3 -m venv .venv`
3. Activate the `venv` by running:
   - Linux/MacOS: `source .venv/bin/activate`
   - Windows: `.\.venv\Scripts\activate`
4. Run `pip install pygame` to install the library

See screenshot in Windows below:

![venv instructions](screenshots/venv_install.png)

If all of this worked, and you use VSCode then you will see the python version in the bottom right of the window. Additionally, if you type `python --version` in the terminal it will let you know your current version. To check if you have pygame installed type `pip list` within your virtual environment and look for pygame in the list.

Every time you program you will have to switch to the virtual environment by activating it like in step 2 or let VSCode handle it for you.

### How to Run Tests

As in the first assignment there will be a pipeline that runs tests on your implementation. You will see them in the Gitlab web interface.

### Disclaimer on AI Tools

Using AI tools for programming is encouraged. Be aware of the following:

1. Think while you use them and do not blindly copy. AI can write code, but more importantly: can explain code
2. Do not submit copy & pasted answers as your own work **without thoroughly understanding** the code
3. If you use AI in other lectures, please ask beforehand if they are allowed
4. We are well aware that an AI can simply create such a Tetris game for you. This is why we will test your understanding of the code and not if you implemented it yourself. Understand what you copy!

### Submission

- **Tag** your submission as `a2` and push the tag to this repository to submit your solution. (e.g. [via the GitLab UI](https://docs.gitlab.com/ee/user/project/repository/tags/#from-the-ui))

### General Remarks

- You are not allowed to import any packages apart from the ones that are already imported.
- You have to do this assignment on your own.
- If you think the assignment instructions are unclear, please contact your tutors [via Discord](https://discord.gg/F59rucbr2r) as soon as possible.
- This document might be edited and improved throughout the semester. You can find a list
  of changes in the [changelog](#changelog).

### Grading

- Your submission will both be automatically and manually checked by a tutor.
- You can receive up to 35 points (out of 100 in the whole course) for this assignment.
- The deadline(10.01.2025 23:59) is a **hard deadline**. That means that after the deadline, submissions will no longer be possible which will unfortunately result in no points for this assignment.
- Note that you can submit and change your submission at any time before the deadline, so do not wait for the last minute to upload your solution.

## Tests

As in the first assignment, we provide a test system to see how many points you have. Find these tests in the repository, whenever you push a change the tests will run. Some of these will be public for you to see if your implementation of certain parts are correct. It is important that you learn to debug and find errors yourself, do not solely rely on the tests!

## Tasks

The following is a step-by-step guide to help you with this task. You do not have to follow these steps, they are a recommended sequence of coding parts to implement. For each step there will be a description what to do and how to approach that part. Each step is marked in the code.
You might also want to familiarize yourself with the [framework](./framework.py) before you start coding.

### Step 1: Block.init()

Your task here is first to set the color. Change the line `self.color = 'red'` to the color depending on the block. Do this by accessing the [dictionary](https://www.w3schools.com/python/python_dictionaries.asp) `game.block_colors[]` (lines 12-20) from the framework to get the color of a certain block.

As soon as you have set the color of the new block you should see the following when you run the code:

<a id="correct-color"></a>
![correct_color](screenshots/part1_color.png)  
The newly added block does not move yet.

The second part is to add a rotation to the block. This must be done randomly, use the function [random.randrange()](https://www.w3schools.com/python/ref_random_randrange.asp). The number of rotations for each block is defined in the framework, access `game.block_list` (lines 47 - 112). Every block in Tetris has a name:

![Name of all blocks in Tetris](screenshots/block_names.jpg)

The following is a dictionary of the possible blocks with each entry having their corresponding rotations:

```python
orangeRicky [['..x', 'xxx'], ['x.', 'x.', 'xx'], ['xxx', 'x..'], ['xx', '.x', '.x']]
blueRicky [['x..', 'xxx'], ['xx', 'x.', 'x.'], ['xxx', '..x'], ['.x', '.x', 'xx']]
clevelandZ [['xx.', '.xx'], ['.x', 'xx', 'x.'], ['xx.', '.xx'], ['.x', 'xx', 'x.']]
rhodeIslandZ [['.xx', 'xx.'], ['x.', 'xx', '.x'], ['.xx', 'xx.'], ['x.', 'xx', '.x']]
hero [['xxxx'], ['x', 'x', 'x', 'x']]
teewee [['.x.', 'xxx'], ['x.', 'xx', 'x.'], ['xxx', '.x.'], ['.x', 'xx', '.x']]
smashBoy [['xx', 'xx']]
```

This is how each block is defined. E.g. the simplest block `smashBoy` is just a square: `['xx', 'xx']`. This block does not have any rotations since if you rotate it the block does not change.

The hero block is the block that was seen in [this image](#correct-color). In the screenshot above this is defined by either being `[xxxx]` or `['x', 'x', 'x', 'x']`. This is either 4 spaces next to each other on the board or 4 squares on top of each other, so just a straight line.

Each block is an array of arrays. Each entry of the outer array are a possible rotation of the block. E.g. the 0-th rotation of the `orangeRicky` block looks like this:

<a id="orangeRicky0"></a>
![orangeRicky0](screenshots/orangeRicky0.png)

Above we saw how this looks in the array, the top line of this is `['..x', 'xxx']`, each `.` representing an empty field, while the `x` represent parts of the block. From this we can tell that the block is 2 fields high and 3 fields wide.

The first rotation of the `orangeRicky` looks like this:

<a id="orangeRicky1"></a>
![orangeRicky1](screenshots/orangeRicky1.png)

Here we can see that the block is 3 fields high and 2 fields wide. In the array above this looks like this: `['x.', 'x.', 'xx']`. Again the `.` representing empty squares in the field and the `x` representing parts of the block.
All blocks are defined like this and their different ways to be represented are their `rotation_options`. You will need these later to rotate your blocks.

If you have done this step correctly then the current and/or the next block should sometimes be generated vertically, sometimes horizontally. For the beginning we will only use the `hero` block, as this makes testing and debugging easier. Later we will select blocks randomly.

### Step 2: right_rotation() and left_rotation()

Next we rotate the block. I.e. if a user presses the `q` key the block should rotate counterclockwise once, vice versa for the `e` key.  
To do this access the `self.rotation` variable and changing it by 1 depending on the direction of the movement. To apply the new rotation access `self.set_shape()`, using `rotation_options[]` as input to the function. Choose the right rotation. Don't forget to check for out of bounds errors!
This will be difficult to test but in the next step we will add the keys to rotate the blocks.

### Step 3: Game.run_game()

This part of the task is done in the [main game loop](https://gameprogrammingpatterns.com/game-loop.html). The main game loop can be found in your `Game.run_game(self)` marked with `# GameLoop`. Here the block has to move down automatically. For this you will need to access the x and y coordinates of the blocks. In the `run_game()` function you have the variables `current_block`, `next_block` and `self.board`. The board is a 2D array of the current board state with the top left of the board's coordinates being x = y = 0. The board changes during the game, but the basic board is a bunch of `.`'s. Each of these dots shows an empty square in the board. A block then changes the board to the color of the block by exchanging the `.` of the empty squares with `x`'s where the block is. You will only have to change the movement of the block. The framework will take care of coloring the board at the correct field.

You can first start by simply moving the block downwards in each iteration of the loop. Do this in the if/else below the ifs that check the input keys. Later this will depend on if the block can still move (i.e. is colliding with a block on the game board or if it is at the bottom of the game board). For now, it is enough to simply move the block downwards. If you do this part correctly then the block moves down automatically. The block currently still moves through the bottom of the board since we do not check where the block should stop moving.

Then you can start to add the left and right key events. So if you press the `right arrow` key or the `d` key on your keyboard the block should move to the right. You can change this by changing the x coordinate of the block. You will have to do the same thing for the `left`/`a` key and the `down`/`s` key. Write these parts into the predefined ifs for each key. We will later check if the moves are actually valid or not.

If you have done this correctly then you should be able to move the block down and sideways.

Add the key inputs by adding the rotation keys. `q` rotates a block counterclockwise and `e` rotates the block clockwise. You will later check if these moves are valid. For now, it is enough to just implement the rotation, later we will come back to implement the checks if any move is valid.

The next step is to check if a given set of coordinates is on the board. This is done in the function `is_coordinate_on_board`. You can find the game board boundaries by accessing `self.board_width` and `self.board_height`.

This is tested, so if the corresponding test fails, then you have not yet implemented this correctly.

You can also test this as soon as you have implemented [Step 5](#step-5-is_block_on_valid_position) and added the checks to the key presses from [Step 2](#step-2-gamerun_game).

### Step 4: is_coordinate_on_board()

The next step is to check if a given set of coordinates is on the board. This is done in the function `is_coordinate_on_board`. You can find the game board boundaries by accessing `self.board_width` and `self.board_height`. Return `True` if the coordinate is on the board, `False` if it is not.

The framework will have some tests but do not rely on them, think about the edge cases yourself!

### Step 5: is_block_on_valid_position()

This function is used to check if any movement is valid. This is done by checking if the block is on a valid position whenever the position would be changed. E.g. if the user tries to move the block to the right you must check if the block would be at a valid position at that point. If it is an invalid position then the input can be ignored.

Use the `is_coordinate_on_board()` function which was implemented in [Step 3](#step-3-check-if-a-given-set-of-coordinates-is-on-the-board). Later check if a move would make the block collide with another block already added to the board. For now, it is enough to check if the move is still on the board.

![blockoutside](screenshots/blockoutside.png)

This is obviously _not_ a valid position for a block to be on. Make sure this doesn't happen!

Call this function in each key events in [Step 3](#step-3-gamerun_game) to test if they work. If the user wants to move a block to the left check if that move is valid. If the move is not valid then do not move the block to the left. Same for moving to the right and for rotating.

There are some tests for this function to see if it works as intended but again test this yourself!

### Step 6: add_block_to_board()

This function adds a block to the game board once it cannot move anymore. Loop through the block (`block.height`, `block.width`) and set the game board at the correct position to `block.color`. Call this function after checking if a block cannot move downwards anymore in the `run_game()` function at the right position.

Additionally, since we now have blocks on the board, we need some collision detection. Add collision detection to the [is_block_on_valid_position()](#step-5-is_block_on_valid_position) function.

![block on board](screenshots/blockonboard.png)

This is what it looks like after a few blocks have been added to the board.

If this works you should see blocks being added to the board when they cannot move down anymore.

### Step 7: check_row_complete()

This function checks if a line is complete: there are blocks everywhere in one row – thus ready to be removed. Returns `True` if that is the case, `False` otherwise. You will receive a y-coordinate (a row). You must check if that row is full. Loop through all x-coordinates on that row and check if the game board (`self.gameboard[x][y]`) is not empty at each position in that row.

![fullRow](screenshots/fullline.png)

This is a full row. If this happens the row is full, the function returns `True` and the row should be removed using [remove_complete_row()](<#step8-remove_complete_row()>).

### Step 8: remove_complete_row()

This function removes all complete lines and returns the number of removed lines. You can do this by looping through all rows of the board and calling [check_row_complete()](#step-7-check_row_complete) on each row. If a row is full you have to delete these and move all rows above down by one. Feel free to remove the provided lines in the function if they are not helpful. Do not be scared of nested loops here. Call this function after adding a block to the board in the `run_game()` function.

Return the number of lines removed, this will be needed in the [calculate_new_score()](#step-9-calculate_new_score) function.

If the implementation is correct then the rows should be removed whenever one is filled up. You can test this yourself.

### Step 9: calculate_new_score()

As the name suggests, this function is used to calculate the updated score when you remove lines. It takes a number of lines removed and the current level. First you will have to implement the `self.score_dictionary` in the `run_game()` function. Use the passed values `lines_removed`, `level` and `self.score_dictionary` to compute the score accordingly. This function does not need a return value. Call this function after removing complete rows.

Completing 1 line rewards the player with 40 points, 2 lines 100 points, 3 lines 300 points and 4 lines 1200. Multiply this by the level modifier to compute the points the player should receive.

![scoreincrease](screenshots/scoreincrease.png)

In this example the player managed to complete 2 lines at the same time and one line after that granting them a total of 100 + 40 = 140 points.

Test your implementation by playing the game and filling up new lines and computing the new score

### Step 10: set_game_speed()

Here all you have to do is increase the speed of the game by the amount passed to the function. No need to return any value, adjust `self.speed` accordingly.

This function can be tested in combination with [calculate_new_level()](#step-11-calculate_new_level).

### Step 11: calculate_new_level()

The level increases whenever the number of points increases by a multiple of 300. I.e. if the user has 280 points and receives 40 they will then be at 320 points, increasing the level by 1. Another example: the user is on 200 points and then completes 4 lines to receive 1200 points. The new level should then be set to 4 above the previous level. So in this last function correlating to the points of the game increase/set the level to the `score/300`. In addition to this increase the speed of the game by the level increased. I.e. should the level increase by 4 also increase the speed by 4.

![levelup](screenshots/levelup.png)

After removing 3 lines the player receives 300 points, the level increases by one and the speed as well.

This again can be tested by playing the game and receiving enough points to increase the level.

### Step 12: get_new_block()

Randomize getting a new block. Delete the selection of the `hero` block and choose a random block instead. Similar as in [Step 1](#step-1-blockinit), access the [random library](https://docs.python.org/3/library/random.html), this time using the [random.choice()](https://www.w3schools.com/python/ref_random_choice.asp) function instead. Access the key values of the `block_list` [dictionary](https://www.w3schools.com/python/python_dictionaries.asp) in the framework.

If this function works then you should receive a random block in the game instead of the same `hero` block with each try. For example:

![random blocks](screenshots/random_blocks.png)

In this screenshot the next block and the current block are both randomly selected.

---

If you have implemented all of these steps correctly you should be done. Check the test system to see if you are passing the tests.

**_And don't forget to tag your submission!!_**

## Changelog

- 2024-11-07: 16:00 Initial release
- 2024-11-07: 16:10 Changed screenshot linking
- 2024-11-08: 13:40 Added gitignore