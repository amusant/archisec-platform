TARGET=main
SRC_CXX=$(wildcard src/*.cpp) $(wildcard runs/*.cpp) $(wildcard src/**/*.cpp)

SRC_H_CXX=$(wildcard include/*.hh)
GXX=gcc
OPTI=-ffast-math -march=native -g -O2 # -flto -Ofast 
LIB_FLAGS=  -Lusr/local/lib -lc_nonshared -static-libgcc  -lgmpxx -lgmp -lcrypto -lssl -lpthread -lstdc++ 
CXX_FLAGS= -Wall -Wextra -std=c++17
PROFILE_FLAGS= #-pg #-pg -fprofile-instr-generate -fcoverage-mapping #-pg
HH_INCLUDE=-Iinclude -Iusr/local/include

%.o:%.cpp $(SRC_H_CXX)
	$(GXX) -c $< $(OPTI) $(PROFILE_FLAGS)  $(HH_INCLUDE) $(CXX_FLAGS) -o $@

$(TARGET):$(SRC_CXX:%.cpp=%.o) 
	$(GXX) $(OPTI)  $(PROFILE_FLAGS) $(CXX_FLAGS) $^ -o $(TARGET) $(LIB_FLAGS)
clean:
	rm $(SRC_CXX:%.cpp=%.o) 
profile:
	llvm-profdata merge -sparse default.profraw -o default.profdata
	llvm-cov show -show-line-counts-or-regions --show-regions=1 --show-expansions $(TARGET) -instr-profile=default.profdata
	llvm-cov report $(TARGET) -instr-profile=default.profdata
default: $(TARGET)
