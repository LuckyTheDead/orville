# CMake generated Testfile for 
# Source directory: /home/lucky/workspace/endless-sky/tests
# Build directory: /home/lucky/workspace/endless-sky/build/tests
# 
# This file includes the relevant testing commands required for 
# testing this directory and lists subdirectories to be tested as well.
include("/home/lucky/workspace/endless-sky/build/tests/IntegrationTests_tests.cmake")
add_test([=[unit]=] "/home/lucky/workspace/endless-sky/build/tests/endless-sky-tests")
set_tests_properties([=[unit]=] PROPERTIES  LABELS "unit" WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests" _BACKTRACE_TRIPLES "/home/lucky/workspace/endless-sky/tests/CMakeLists.txt;97;add_test;/home/lucky/workspace/endless-sky/tests/CMakeLists.txt;0;")
add_test([=[benchmark]=] "/home/lucky/workspace/endless-sky/build/tests/endless-sky-tests" "[!benchmark]")
set_tests_properties([=[benchmark]=] PROPERTIES  LABELS "benchmark" WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests" _BACKTRACE_TRIPLES "/home/lucky/workspace/endless-sky/tests/CMakeLists.txt;99;add_test;/home/lucky/workspace/endless-sky/tests/CMakeLists.txt;0;")
