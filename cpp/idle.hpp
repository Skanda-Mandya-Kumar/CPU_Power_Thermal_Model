#pragma once
#include <optional>
struct IdleDomain{enum State{Active,Shallow,Deep,Waking};State state=Active;bool isolated=false,powered=true,clock=true;std::optional<int> reg=0,saved;unsigned remaining=0;
 bool enter(bool deep){if(state!=Active)return false;clock=false;if(deep){saved=reg;isolated=true;powered=false;reg.reset();}state=deep?Deep:Shallow;return true;}
 bool wake(){if(state!=Deep&&state!=Shallow)return false;powered=true;remaining=3;state=Waking;return true;}
 void tick(){if(state==Waking&&!--remaining){if(isolated)reg=saved;isolated=false;clock=true;state=Active;}}
 bool valid()const{return (powered||isolated)&&(!clock||(powered&&!isolated));}
};
