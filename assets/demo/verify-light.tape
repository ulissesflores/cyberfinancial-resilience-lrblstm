# Records the README tests and the repository tests. Run from the repository root with the project environment first on PATH: vhs assets/demo/verify-light.tape
Output assets/demo/verify-light.gif
Set Shell "bash"
Set FontSize 16
Set Width 1100
Set Height 560
Set Padding 30
Set Theme "Github"
Set TypingSpeed 45ms
Env PS1 "$ "
Hide
Type "clear" Enter
Show
Type "python -I -m unittest discover -s tests_readme" Sleep 500ms Enter
Sleep 4s
Type "clear" Enter
Type "python -m pytest -q tests --color=no --disable-warnings -p no:cacheprovider" Sleep 500ms Enter
Sleep 14s
