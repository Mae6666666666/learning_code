banner -w [number] [message] (creates a banner in the terminal like a print function)

cat -n [file_name] [another_file_name] (concatenates two files selected together)

clear (just clears the terminal)

echo $0 (Tells you what shell you’re in)

Nano (makes a file)

nano [file name] (goes into an existing file)

ls -l (is just another way to do ls but in a diff format)

ls -lha (shows all the files including the hidden ones (the ones with a . Before the name. Parent directories have the .. at the beginning))

cd .. (backs out of one directory at a time)

cd ../.. (goes back two directories)

cd - (goes to the directory you were previously in)

cd ~ (goes all the way back im pretty sure)

cat [file_name] (without another file to concatenate it to, will simply read said file and return it. Mainly only good for small files)

more [file_name] (also reads it)

less [file_name] (also reads it)

mv [file_name] [directory_name/file_name]

-f (forcefully overwrites a file)

-n (no overwriting)

-i (interactive overwriting (ask me))

cp [file_name] [file_you_wann_copy_it_to] (the cp copies the first file given and puts it in the second one. You can also do this with copying directories and then just making new ones and adding that directory to it)

rm [file_name] (permanently removes the file given. You can also do this with a directory, but it will ask for conformation if u do this first)

rm -R [file_name] (perma deletes the directory)

ln -s [file_name] [alias] (will make it so the file_name can be seen as the alias u put in too. It’s called a symlink)

find . -name [file_name] (Finds the things in the current directory by the name of file_name)

find . -name [*.format like txt] (finds any file that is in the directory with the .txt format or something else format)

chmod 777 [file_name] (gives access to both reading, writing and execute to said file)

chmod 744 [file_name] (gives access to read write and execute on only the admin, the others can only view)

sudo (in front of many commands like cat, can be used when you don’t have permission for a file you want to access. Sudo lets u bypass this. Admins of that pc can only use sudo I’m pretty sure (the admins are called sudoers lol))

sudo !! (Basically does the previous command entered, but this time basically says gimme permission to it this time)

which (also a prefix like sudo, tells you where this command is being used?)

man (Is a prefix used to manually give what’s inside the command that’s typed after like cat)

date (gives the current date)

uptime (gives how long the system has been running (how long the actual system has ben not rebooted))

who (gives what terminals are up running like if u had two terminals open, it would show it.)

df (will let you see how much disc space you have left)

ps (returns a list of processes that are running for u)

ps -x (shows everything)

ps aux (returns list of processes ad who owns it)

ps -u root (gives everything in the root folder

top (gives running dashboard of the different processes and clears the screen. It refreshes every few seconds) (q to exit out)

To stop processes, you mainly press either control q, q, x, control x or esc key

To forcibly do it, control c will immediately end it. Try not to close the window, sometimes it doesn’t actually quit anything. 

To kill off processes, you do q, and then kill with the process id number:
kill [id_number]
kill -9 [process_id]
Try nit to use kill because the operating system may get confused when you do this and it’s running it

history (returns past commands you used in order)

doing history -[number] (gives you the history number of times] so it can give u the latest 15 commands you’ve used. You cant use negative numbers tho obviously)

!! (Does the command again)

![keyword like cat] (shows when that command has been last used

!$ (refers to the most recent argument)

!-2 (references a command used 2 commands back)

[command] > [file_name] (takes the command and stores its data in the file_name)

e.g: banner -w 50 hello > banner.txt
Then cat banner.txt to show it
Displays hello as a banner in banner.txt

However, this overwrites water was in the banner.txt at first unless you do [command] >> [file_name]

For example:

Doing nano to make a new file
Writing names each line
Exiting out of it
Then doing echo [name] >> [file_name_you_just_made]
Then do cat [file_name]
And you should see that the extra name has been added to the bottom of the text file now ^^

Directing input from a file:

[command] < [file_name] (can only work if file currently exists. 

Doing sort < [file_name] (will show the file contents in the file now sorted alphabetically)

To put the sorted file and save it, you can do:
sort < [file_name] > [different_file_name]

To send a command to somewhere else, you use a piping symbol (|):

cat [file_name] | sort 
 
Another command is uniq:

cat [file_name] | sort | uniq (this will only display the unique words that aren’t repeated	 in the file_name)

ps aux | grep [something] (is used as a search tool to search for anything called [something]. The ps aux shows the whole of the library in terminal)

/dev/null (direct output to it so it can be discarded)

e.g:

ls > /dev/null (will show no output like it normally would in an ls. It was immediately flushed from the system. Its good when you need to perform an action but don’t need the output)

alias (displays currently defined aliases)

alias ll=ls -lah (lets u type in ll for the ls -lah command as a shortcut. You use nano to edit the bash file which is where you can add the aliases. It won’t work on a terminal)

source .[file_name_with_aliases] (will close the file so it can save and then be used next time)

nano [alias_file] 
export PATH="[directory like users/mae/bin/git]”
(This will allow a shortcut to a path. Just like dreamhost) 

To change the command prompt (that ks $ at the beginning of an entry):
You do:
PS1=‘whatever you want’
PS1=‘%n’ (will display the username currently logged into the terminal)

You can set it to anything!! I set it to this: ♥♠♦♣ -->

man [command_name] (will display the information of the command_name)




