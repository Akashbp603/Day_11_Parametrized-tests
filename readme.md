Hello team,
Today demonstrared the todays tasks in the day 11 folder by creating the separate branch day12-ci
During this task understand importance of the CI in  the devopment role when we commit the new changes, whether its working or not automatically without any manual involvement.

CI instruction as below
1.the detailed workflow is the  file of .github/workflows/ci.yml
2.It will runs automatically on every pull requestto main
3.it sets up the python 3.14 version, installs the requiremnts.txt, runs pytest and upload the test report with link.


RUN EVIDENCE.
failing link(demo is 1+1=3)- sha256:93d2067801b72592ba161dc65a22b85dc064d7543134360ac7387cab26c8626f 
Passing run link(10+10=20)-sha256:52e45ffbd16618011f4bf3a520f29511d98c3c0d6bd7daf7a60b000e31bde090

Dependency versions..
python - 3.14
fastAPI - .169.1
Pytest - 9.2.0
Httpx - 0.29.0
full lists are available in he requirements.txt

