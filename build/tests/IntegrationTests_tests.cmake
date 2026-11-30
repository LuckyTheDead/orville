
add_test([==[Abort Take Off On Excess Outfits In Cargo Warning]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Abort Take Off On Excess Outfits In Cargo Warning"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[Abort Take Off On Excess Outfits In Cargo Warning]==] PROPERTIES
		WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
		TIMEOUT 120
		LABELS integration)
add_test([==[[debug] Abort Take Off On Excess Outfits In Cargo Warning]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Abort Take Off On Excess Outfits In Cargo Warning"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-DDEBUG=--debug
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[[debug] Abort Take Off On Excess Outfits In Cargo Warning]==] PROPERTIES
	WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
	LABELS integration-debug)

add_test([==[Afterburner-flight - Simple depart land]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Afterburner-flight - Simple depart land"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[Afterburner-flight - Simple depart land]==] PROPERTIES
		WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
		TIMEOUT 120
		LABELS integration)
add_test([==[[debug] Afterburner-flight - Simple depart land]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Afterburner-flight - Simple depart land"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-DDEBUG=--debug
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[[debug] Afterburner-flight - Simple depart land]==] PROPERTIES
	WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
	LABELS integration-debug)

add_test([==[Atrocity Test - New Atrocity]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Atrocity Test - New Atrocity"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[Atrocity Test - New Atrocity]==] PROPERTIES
		WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
		TIMEOUT 120
		LABELS integration)
add_test([==[[debug] Atrocity Test - New Atrocity]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Atrocity Test - New Atrocity"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-DDEBUG=--debug
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[[debug] Atrocity Test - New Atrocity]==] PROPERTIES
	WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
	LABELS integration-debug)

add_test([==[Capture Uncapturable With Capturable Override]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Capture Uncapturable With Capturable Override"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[Capture Uncapturable With Capturable Override]==] PROPERTIES
		WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
		TIMEOUT 120
		LABELS integration)
add_test([==[[debug] Capture Uncapturable With Capturable Override]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Capture Uncapturable With Capturable Override"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-DDEBUG=--debug
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[[debug] Capture Uncapturable With Capturable Override]==] PROPERTIES
	WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
	LABELS integration-debug)

add_test([==[Checking For A Gifted Ship]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Checking For A Gifted Ship"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[Checking For A Gifted Ship]==] PROPERTIES
		WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
		TIMEOUT 120
		LABELS integration)
add_test([==[[debug] Checking For A Gifted Ship]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Checking For A Gifted Ship"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-DDEBUG=--debug
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[[debug] Checking For A Gifted Ship]==] PROPERTIES
	WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
	LABELS integration-debug)

add_test([==[Clear flagship model condition]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Clear flagship model condition"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[Clear flagship model condition]==] PROPERTIES
		WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
		TIMEOUT 120
		LABELS integration)
add_test([==[[debug] Clear flagship model condition]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Clear flagship model condition"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-DDEBUG=--debug
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[[debug] Clear flagship model condition]==] PROPERTIES
	WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
	LABELS integration-debug)

add_test([==[Conditional Test]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Conditional Test"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[Conditional Test]==] PROPERTIES
		WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
		TIMEOUT 120
		LABELS integration)
add_test([==[[debug] Conditional Test]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Conditional Test"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-DDEBUG=--debug
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[[debug] Conditional Test]==] PROPERTIES
	WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
	LABELS integration-debug)

add_test([==[Conditional Test Goto]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Conditional Test Goto"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[Conditional Test Goto]==] PROPERTIES
		WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
		TIMEOUT 120
		LABELS integration)
add_test([==[[debug] Conditional Test Goto]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Conditional Test Goto"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-DDEBUG=--debug
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[[debug] Conditional Test Goto]==] PROPERTIES
	WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
	LABELS integration-debug)

add_test([==[Conditional Test Out of Bound]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Conditional Test Out of Bound"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[Conditional Test Out of Bound]==] PROPERTIES
		WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
		TIMEOUT 120
		LABELS integration)
add_test([==[[debug] Conditional Test Out of Bound]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Conditional Test Out of Bound"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-DDEBUG=--debug
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[[debug] Conditional Test Out of Bound]==] PROPERTIES
	WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
	LABELS integration-debug)

add_test([==[Crew - A Returning Captain Keeps A Roster]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Crew - A Returning Captain Keeps A Roster"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[Crew - A Returning Captain Keeps A Roster]==] PROPERTIES
		WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
		TIMEOUT 120
		LABELS integration)
add_test([==[[debug] Crew - A Returning Captain Keeps A Roster]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Crew - A Returning Captain Keeps A Roster"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-DDEBUG=--debug
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[[debug] Crew - A Returning Captain Keeps A Roster]==] PROPERTIES
	WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
	LABELS integration-debug)

add_test([==[Crew - The Roster Survives A Reload]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Crew - The Roster Survives A Reload"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[Crew - The Roster Survives A Reload]==] PROPERTIES
		WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
		TIMEOUT 120
		LABELS integration)
add_test([==[[debug] Crew - The Roster Survives A Reload]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Crew - The Roster Survives A Reload"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-DDEBUG=--debug
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[[debug] Crew - The Roster Survives A Reload]==] PROPERTIES
	WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
	LABELS integration-debug)

add_test([==[Ember Wastes Navigation]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Ember Wastes Navigation"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[Ember Wastes Navigation]==] PROPERTIES
		WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
		TIMEOUT 120
		LABELS integration)
add_test([==[[debug] Ember Wastes Navigation]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Ember Wastes Navigation"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-DDEBUG=--debug
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[[debug] Ember Wastes Navigation]==] PROPERTIES
	WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
	LABELS integration-debug)

add_test([==[Enter Name in Conversation]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Enter Name in Conversation"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[Enter Name in Conversation]==] PROPERTIES
		WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
		TIMEOUT 120
		LABELS integration)
add_test([==[[debug] Enter Name in Conversation]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Enter Name in Conversation"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-DDEBUG=--debug
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[[debug] Enter Name in Conversation]==] PROPERTIES
	WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
	LABELS integration-debug)

add_test([==[Exchange - A Commission Begins With Allocation and No Credits]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Exchange - A Commission Begins With Allocation and No Credits"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[Exchange - A Commission Begins With Allocation and No Credits]==] PROPERTIES
		WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
		TIMEOUT 120
		LABELS integration)
add_test([==[[debug] Exchange - A Commission Begins With Allocation and No Credits]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Exchange - A Commission Begins With Allocation and No Credits"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-DDEBUG=--debug
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[[debug] Exchange - A Commission Begins With Allocation and No Credits]==] PROPERTIES
	WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
	LABELS integration-debug)

add_test([==[Exchange - A Government Exchange Is an Ordinary Persisted Condition]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Exchange - A Government Exchange Is an Ordinary Persisted Condition"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[Exchange - A Government Exchange Is an Ordinary Persisted Condition]==] PROPERTIES
		WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
		TIMEOUT 120
		LABELS integration)
add_test([==[[debug] Exchange - A Government Exchange Is an Ordinary Persisted Condition]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Exchange - A Government Exchange Is an Ordinary Persisted Condition"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-DDEBUG=--debug
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[[debug] Exchange - A Government Exchange Is an Ordinary Persisted Condition]==] PROPERTIES
	WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
	LABELS integration-debug)

add_test([==[Exchange - Union Requisition Still Opens at a Union World]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Exchange - Union Requisition Still Opens at a Union World"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[Exchange - Union Requisition Still Opens at a Union World]==] PROPERTIES
		WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
		TIMEOUT 120
		LABELS integration)
add_test([==[[debug] Exchange - Union Requisition Still Opens at a Union World]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Exchange - Union Requisition Still Opens at a Union World"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-DDEBUG=--debug
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[[debug] Exchange - Union Requisition Still Opens at a Union World]==] PROPERTIES
	WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
	LABELS integration-debug)

add_test([==[Flagship Attribute Autoconditions]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Flagship Attribute Autoconditions"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[Flagship Attribute Autoconditions]==] PROPERTIES
		WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
		TIMEOUT 120
		LABELS integration)
add_test([==[[debug] Flagship Attribute Autoconditions]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Flagship Attribute Autoconditions"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-DDEBUG=--debug
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[[debug] Flagship Attribute Autoconditions]==] PROPERTIES
	WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
	LABELS integration-debug)

add_test([==[Flagship Planet Attribute Test]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Flagship Planet Attribute Test"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[Flagship Planet Attribute Test]==] PROPERTIES
		WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
		TIMEOUT 120
		LABELS integration)
add_test([==[[debug] Flagship Planet Attribute Test]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Flagship Planet Attribute Test"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-DDEBUG=--debug
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[[debug] Flagship Planet Attribute Test]==] PROPERTIES
	WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
	LABELS integration-debug)

add_test([==[Hyperjumps To Autocondition]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Hyperjumps To Autocondition"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[Hyperjumps To Autocondition]==] PROPERTIES
		WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
		TIMEOUT 120
		LABELS integration)
add_test([==[[debug] Hyperjumps To Autocondition]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Hyperjumps To Autocondition"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-DDEBUG=--debug
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[[debug] Hyperjumps To Autocondition]==] PROPERTIES
	WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
	LABELS integration-debug)

add_test([==[Illegal Test - Ignore and New Illegal]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Illegal Test - Ignore and New Illegal"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[Illegal Test - Ignore and New Illegal]==] PROPERTIES
		WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
		TIMEOUT 120
		LABELS integration)
add_test([==[[debug] Illegal Test - Ignore and New Illegal]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Illegal Test - Ignore and New Illegal"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-DDEBUG=--debug
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[[debug] Illegal Test - Ignore and New Illegal]==] PROPERTIES
	WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
	LABELS integration-debug)

add_test([==[Investigation - A Refused Anomaly Is A Different Outcome]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Investigation - A Refused Anomaly Is A Different Outcome"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[Investigation - A Refused Anomaly Is A Different Outcome]==] PROPERTIES
		WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
		TIMEOUT 120
		LABELS integration)
add_test([==[[debug] Investigation - A Refused Anomaly Is A Different Outcome]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Investigation - A Refused Anomaly Is A Different Outcome"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-DDEBUG=--debug
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[[debug] Investigation - A Refused Anomaly Is A Different Outcome]==] PROPERTIES
	WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
	LABELS integration-debug)

add_test([==[Investigation - An Unfinished Survey Records Nothing]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Investigation - An Unfinished Survey Records Nothing"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[Investigation - An Unfinished Survey Records Nothing]==] PROPERTIES
		WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
		TIMEOUT 120
		LABELS integration)
add_test([==[[debug] Investigation - An Unfinished Survey Records Nothing]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Investigation - An Unfinished Survey Records Nothing"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-DDEBUG=--debug
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[[debug] Investigation - An Unfinished Survey Records Nothing]==] PROPERTIES
	WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
	LABELS integration-debug)

add_test([==[Investigation - Evidence and Discovery Persist]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Investigation - Evidence and Discovery Persist"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[Investigation - Evidence and Discovery Persist]==] PROPERTIES
		WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
		TIMEOUT 120
		LABELS integration)
add_test([==[[debug] Investigation - Evidence and Discovery Persist]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Investigation - Evidence and Discovery Persist"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-DDEBUG=--debug
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[[debug] Investigation - Evidence and Discovery Persist]==] PROPERTIES
	WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
	LABELS integration-debug)

add_test([==[Job Board During Mission Test]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Job Board During Mission Test"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[Job Board During Mission Test]==] PROPERTIES
		WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
		TIMEOUT 120
		LABELS integration)
add_test([==[[debug] Job Board During Mission Test]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Job Board During Mission Test"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-DDEBUG=--debug
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[[debug] Job Board During Mission Test]==] PROPERTIES
	WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
	LABELS integration-debug)

add_test([==[Job Board Mission From Map Test]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Job Board Mission From Map Test"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[Job Board Mission From Map Test]==] PROPERTIES
		WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
		TIMEOUT 120
		LABELS integration)
add_test([==[[debug] Job Board Mission From Map Test]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Job Board Mission From Map Test"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-DDEBUG=--debug
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[[debug] Job Board Mission From Map Test]==] PROPERTIES
	WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
	LABELS integration-debug)

add_test([==[Job Board Mission From Planet Test]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Job Board Mission From Planet Test"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[Job Board Mission From Planet Test]==] PROPERTIES
		WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
		TIMEOUT 120
		LABELS integration)
add_test([==[[debug] Job Board Mission From Planet Test]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Job Board Mission From Planet Test"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-DDEBUG=--debug
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[[debug] Job Board Mission From Planet Test]==] PROPERTIES
	WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
	LABELS integration-debug)

add_test([==[Landing in a system with multiple planets]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Landing in a system with multiple planets"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[Landing in a system with multiple planets]==] PROPERTIES
		WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
		TIMEOUT 120
		LABELS integration)
add_test([==[[debug] Landing in a system with multiple planets]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Landing in a system with multiple planets"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-DDEBUG=--debug
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[[debug] Landing in a system with multiple planets]==] PROPERTIES
	WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
	LABELS integration-debug)

add_test([==[Loading and Reloading]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Loading and Reloading"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[Loading and Reloading]==] PROPERTIES
		WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
		TIMEOUT 120
		LABELS integration)
add_test([==[[debug] Loading and Reloading]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Loading and Reloading"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-DDEBUG=--debug
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[[debug] Loading and Reloading]==] PROPERTIES
	WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
	LABELS integration-debug)

add_test([==[Loading and Saving]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Loading and Saving"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[Loading and Saving]==] PROPERTIES
		WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
		TIMEOUT 120
		LABELS integration)
add_test([==[[debug] Loading and Saving]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Loading and Saving"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-DDEBUG=--debug
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[[debug] Loading and Saving]==] PROPERTIES
	WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
	LABELS integration-debug)

add_test([==[Outfitter Mission Test]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Outfitter Mission Test"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[Outfitter Mission Test]==] PROPERTIES
		WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
		TIMEOUT 120
		LABELS integration)
add_test([==[[debug] Outfitter Mission Test]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Outfitter Mission Test"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-DDEBUG=--debug
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[[debug] Outfitter Mission Test]==] PROPERTIES
	WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
	LABELS integration-debug)

add_test([==[Plugin Installed Autocondition]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Plugin Installed Autocondition"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[Plugin Installed Autocondition]==] PROPERTIES
		WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
		TIMEOUT 120
		LABELS integration)
add_test([==[[debug] Plugin Installed Autocondition]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Plugin Installed Autocondition"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-DDEBUG=--debug
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[[debug] Plugin Installed Autocondition]==] PROPERTIES
	WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
	LABELS integration-debug)

add_test([==[Requisition - Panel Opens at a Union Planet]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Requisition - Panel Opens at a Union Planet"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[Requisition - Panel Opens at a Union Planet]==] PROPERTIES
		WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
		TIMEOUT 120
		LABELS integration)
add_test([==[[debug] Requisition - Panel Opens at a Union Planet]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Requisition - Panel Opens at a Union Planet"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-DDEBUG=--debug
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[[debug] Requisition - Panel Opens at a Union Planet]==] PROPERTIES
	WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
	LABELS integration-debug)

add_test([==[Requisition - Quartermaster Orientation Opens the Service Record]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Requisition - Quartermaster Orientation Opens the Service Record"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[Requisition - Quartermaster Orientation Opens the Service Record]==] PROPERTIES
		WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
		TIMEOUT 120
		LABELS integration)
add_test([==[[debug] Requisition - Quartermaster Orientation Opens the Service Record]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Requisition - Quartermaster Orientation Opens the Service Record"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-DDEBUG=--debug
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[[debug] Requisition - Quartermaster Orientation Opens the Service Record]==] PROPERTIES
	WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
	LABELS integration-debug)

add_test([==[Save To Default Snapshot]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Save To Default Snapshot"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[Save To Default Snapshot]==] PROPERTIES
		WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
		TIMEOUT 120
		LABELS integration)
add_test([==[[debug] Save To Default Snapshot]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Save To Default Snapshot"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-DDEBUG=--debug
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[[debug] Save To Default Snapshot]==] PROPERTIES
	WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
	LABELS integration-debug)

add_test([==[Saving during conversation]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Saving during conversation"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[Saving during conversation]==] PROPERTIES
		WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
		TIMEOUT 120
		LABELS integration)
add_test([==[[debug] Saving during conversation]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Saving during conversation"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-DDEBUG=--debug
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[[debug] Saving during conversation]==] PROPERTIES
	WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
	LABELS integration-debug)

add_test([==[Sell 0 ships]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Sell 0 ships"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[Sell 0 ships]==] PROPERTIES
		WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
		TIMEOUT 120
		LABELS integration)
add_test([==[[debug] Sell 0 ships]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Sell 0 ships"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-DDEBUG=--debug
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[[debug] Sell 0 ships]==] PROPERTIES
	WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
	LABELS integration-debug)

add_test([==[Sell 1 ship]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Sell 1 ship"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[Sell 1 ship]==] PROPERTIES
		WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
		TIMEOUT 120
		LABELS integration)
add_test([==[[debug] Sell 1 ship]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Sell 1 ship"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-DDEBUG=--debug
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[[debug] Sell 1 ship]==] PROPERTIES
	WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
	LABELS integration-debug)

add_test([==[Sell 2 ships]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Sell 2 ships"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[Sell 2 ships]==] PROPERTIES
		WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
		TIMEOUT 120
		LABELS integration)
add_test([==[[debug] Sell 2 ships]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Sell 2 ships"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-DDEBUG=--debug
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[[debug] Sell 2 ships]==] PROPERTIES
	WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
	LABELS integration-debug)

add_test([==[Sell 3 ships]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Sell 3 ships"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[Sell 3 ships]==] PROPERTIES
		WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
		TIMEOUT 120
		LABELS integration)
add_test([==[[debug] Sell 3 ships]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Sell 3 ships"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-DDEBUG=--debug
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[[debug] Sell 3 ships]==] PROPERTIES
	WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
	LABELS integration-debug)

add_test([==[Sell Outfit On Take Off]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Sell Outfit On Take Off"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[Sell Outfit On Take Off]==] PROPERTIES
		WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
		TIMEOUT 120
		LABELS integration)
add_test([==[[debug] Sell Outfit On Take Off]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Sell Outfit On Take Off"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-DDEBUG=--debug
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[[debug] Sell Outfit On Take Off]==] PROPERTIES
	WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
	LABELS integration-debug)

add_test([==[Shipyard Capture]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Shipyard Capture"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[Shipyard Capture]==] PROPERTIES
		WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
		TIMEOUT 120
		LABELS integration)
add_test([==[[debug] Shipyard Capture]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Shipyard Capture"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-DDEBUG=--debug
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[[debug] Shipyard Capture]==] PROPERTIES
	WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
	LABELS integration-debug)

add_test([==[Shipyard Mission Test]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Shipyard Mission Test"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[Shipyard Mission Test]==] PROPERTIES
		WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
		TIMEOUT 120
		LABELS integration)
add_test([==[[debug] Shipyard Mission Test]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Shipyard Mission Test"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-DDEBUG=--debug
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[[debug] Shipyard Mission Test]==] PROPERTIES
	WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
	LABELS integration-debug)

add_test([==[Store Outfit On Take Off]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Store Outfit On Take Off"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[Store Outfit On Take Off]==] PROPERTIES
		WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
		TIMEOUT 120
		LABELS integration)
add_test([==[[debug] Store Outfit On Take Off]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Store Outfit On Take Off"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-DDEBUG=--debug
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[[debug] Store Outfit On Take Off]==] PROPERTIES
	WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
	LABELS integration-debug)

add_test([==[Taking Ship With Outfits And Unconstrained]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Taking Ship With Outfits And Unconstrained"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[Taking Ship With Outfits And Unconstrained]==] PROPERTIES
		WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
		TIMEOUT 120
		LABELS integration)
add_test([==[[debug] Taking Ship With Outfits And Unconstrained]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Taking Ship With Outfits And Unconstrained"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-DDEBUG=--debug
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[[debug] Taking Ship With Outfits And Unconstrained]==] PROPERTIES
	WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
	LABELS integration-debug)

add_test([==[Test-Framework - Calling other functions]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Test-Framework - Calling other functions"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[Test-Framework - Calling other functions]==] PROPERTIES
		WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
		TIMEOUT 120
		LABELS integration)
add_test([==[[debug] Test-Framework - Calling other functions]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Test-Framework - Calling other functions"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-DDEBUG=--debug
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[[debug] Test-Framework - Calling other functions]==] PROPERTIES
	WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
	LABELS integration-debug)

add_test([==[Test-Framework - Conditions Arithmetic and Loops]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Test-Framework - Conditions Arithmetic and Loops"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[Test-Framework - Conditions Arithmetic and Loops]==] PROPERTIES
		WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
		TIMEOUT 120
		LABELS integration)
add_test([==[[debug] Test-Framework - Conditions Arithmetic and Loops]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Test-Framework - Conditions Arithmetic and Loops"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-DDEBUG=--debug
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[[debug] Test-Framework - Conditions Arithmetic and Loops]==] PROPERTIES
	WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
	LABELS integration-debug)

add_test([==[Test-Framework - Empty Test Sequence]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Test-Framework - Empty Test Sequence"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[Test-Framework - Empty Test Sequence]==] PROPERTIES
		WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
		TIMEOUT 120
		LABELS integration)
add_test([==[[debug] Test-Framework - Empty Test Sequence]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Test-Framework - Empty Test Sequence"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-DDEBUG=--debug
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[[debug] Test-Framework - Empty Test Sequence]==] PROPERTIES
	WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
	LABELS integration-debug)

add_test([==[Test-Framework - Empty Testcase]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Test-Framework - Empty Testcase"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[Test-Framework - Empty Testcase]==] PROPERTIES
		WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
		TIMEOUT 120
		LABELS integration)
add_test([==[[debug] Test-Framework - Empty Testcase]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Test-Framework - Empty Testcase"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-DDEBUG=--debug
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[[debug] Test-Framework - Empty Testcase]==] PROPERTIES
	WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
	LABELS integration-debug)

add_test([==[Test-Framework - Load Depart Land]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Test-Framework - Load Depart Land"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[Test-Framework - Load Depart Land]==] PROPERTIES
		WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
		TIMEOUT 120
		LABELS integration)
add_test([==[[debug] Test-Framework - Load Depart Land]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Test-Framework - Load Depart Land"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-DDEBUG=--debug
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[[debug] Test-Framework - Load Depart Land]==] PROPERTIES
	WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
	LABELS integration-debug)

add_test([==[Test-Framework - Mission Injection]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Test-Framework - Mission Injection"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[Test-Framework - Mission Injection]==] PROPERTIES
		WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
		TIMEOUT 120
		LABELS integration)
add_test([==[[debug] Test-Framework - Mission Injection]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Test-Framework - Mission Injection"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-DDEBUG=--debug
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[[debug] Test-Framework - Mission Injection]==] PROPERTIES
	WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
	LABELS integration-debug)

add_test([==[Test-Framework - Navigate]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Test-Framework - Navigate"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[Test-Framework - Navigate]==] PROPERTIES
		WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
		TIMEOUT 120
		LABELS integration)
add_test([==[[debug] Test-Framework - Navigate]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Test-Framework - Navigate"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-DDEBUG=--debug
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[[debug] Test-Framework - Navigate]==] PROPERTIES
	WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
	LABELS integration-debug)

add_test([==[Test-Framework - Recursive Calling]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Test-Framework - Recursive Calling"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[Test-Framework - Recursive Calling]==] PROPERTIES
		WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
		TIMEOUT 120
		LABELS integration)
add_test([==[[debug] Test-Framework - Recursive Calling]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Test-Framework - Recursive Calling"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-DDEBUG=--debug
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[[debug] Test-Framework - Recursive Calling]==] PROPERTIES
	WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
	LABELS integration-debug)

add_test([==[Test-Framework - UI Keyboard controls]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Test-Framework - UI Keyboard controls"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[Test-Framework - UI Keyboard controls]==] PROPERTIES
		WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
		TIMEOUT 120
		LABELS integration)
add_test([==[[debug] Test-Framework - UI Keyboard controls]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Test-Framework - UI Keyboard controls"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-DDEBUG=--debug
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[[debug] Test-Framework - UI Keyboard controls]==] PROPERTIES
	WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
	LABELS integration-debug)

add_test([==[Timer - Simple 1 second timer]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Timer - Simple 1 second timer"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[Timer - Simple 1 second timer]==] PROPERTIES
		WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
		TIMEOUT 120
		LABELS integration)
add_test([==[[debug] Timer - Simple 1 second timer]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Timer - Simple 1 second timer"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-DDEBUG=--debug
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[[debug] Timer - Simple 1 second timer]==] PROPERTIES
	WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
	LABELS integration-debug)

add_test([==[To Accept Blocks Accepts When Conditions Fail]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=To Accept Blocks Accepts When Conditions Fail"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[To Accept Blocks Accepts When Conditions Fail]==] PROPERTIES
		WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
		TIMEOUT 120
		LABELS integration)
add_test([==[[debug] To Accept Blocks Accepts When Conditions Fail]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=To Accept Blocks Accepts When Conditions Fail"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-DDEBUG=--debug
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[[debug] To Accept Blocks Accepts When Conditions Fail]==] PROPERTIES
	WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
	LABELS integration-debug)

add_test([==[Wormhole Navigation]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Wormhole Navigation"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[Wormhole Navigation]==] PROPERTIES
		WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
		TIMEOUT 120
		LABELS integration)
add_test([==[[debug] Wormhole Navigation]==] "/usr/bin/cmake"
		"-DES=/home/lucky/workspace/endless-sky/build/endless-sky"
		"-DTEST_CONFIGS=/home/lucky/workspace/endless-sky/build/tests/integration_configs"
		"-Dtest=Wormhole Navigation"
		"-DRESOURCE_PATH=/home/lucky/workspace/endless-sky"
		"-DES_CONFIG=/home/lucky/workspace/endless-sky/tests/integration/config"
		-DDEBUG=--debug
		-P "/home/lucky/workspace/endless-sky/tests/integration/RunIntegrationTest.cmake")
set_tests_properties([==[[debug] Wormhole Navigation]==] PROPERTIES
	WORKING_DIRECTORY "/home/lucky/workspace/endless-sky/tests"
	LABELS integration-debug)
