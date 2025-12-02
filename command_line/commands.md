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