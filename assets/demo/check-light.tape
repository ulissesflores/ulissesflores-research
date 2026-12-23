# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
# Records the index check and the tests. Run from the repository root: vhs assets/demo/check-light.tape
Output assets/demo/check-light.gif
Set Shell "bash"
Set FontSize 16
Set Width 1100
Set Height 460
Set Padding 20
Set Theme "Github"
Set TypingSpeed 45ms
Env PS1 "$ "
Hide
Type "clear" Enter
Show
Type "python3 -I scripts/check_index.py" Sleep 500ms Enter
Sleep 3s
Type "python3 -m unittest discover -s tests 2>&1 | tail -3" Sleep 500ms Enter
Sleep 5s
