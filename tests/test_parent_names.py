from pathlib import Path
import unittest
from lupa.lua51 import LuaRuntime
class ParentNameTests(unittest.TestCase):
 def test_direct_and_anonymous_parent_keys_preserve_names(self):
  l=self.runtime();l.execute("assert(resolve({GetName=function()return 'Direct'end})=='Direct');root={GetName=function()return 'Root'end};middle={GetParent=function()return root end};root.Middle=middle;leaf={GetParent=function()return middle end};middle.Leaf=leaf;assert(resolve(leaf)=='Root.Middle.Leaf');leaf.GetParentKey=function()return 'NativeKey'end;assert(resolve(leaf)=='Root.Middle.NativeKey')")
 def test_parent_cycle_and_depth_exhaustion_return_without_recursing(self):
  l=self.runtime();l.execute("a={};b={};a.child=b;b.child=a;a.GetParent=function()return b end;b.GetParent=function()return a end;local ok,v=pcall(resolve,a);assert(ok and v==nil);local reads=0;local f={GetName=function()reads=reads+1;return 'Root'end};for i=1,100 do local p=f;local c={GetName=function()reads=reads+1 end,GetParent=function()return p end};p.child=c;f=c end;assert(resolve(f)==nil and reads<=50)")
 def test_forbidden_inaccessible_and_secret_parent_data_are_not_read(self):
  l=self.runtime();l.execute("local f={IsForbidden=function()return true end,GetName=function()error('must not read')end};assert(resolve(f)==nil);f.IsForbidden=nil;f.CanBeAccessedInContext=function()return false end;assert(resolve(f)==nil);issecretvalue=function(v)return v=='secret'end;assert(resolve({GetName=function()return 'secret'end})==nil)")
 def runtime(self):
  s=(Path(__file__).resolve().parents[1]/'LibGetFrame-1.0.lua').read_text('utf-8-sig');a=s.index('local function recurseGetName(');b=s.index('\nlocal notAUnitFrameTypeAttribute',a);l=LuaRuntime();l.execute('local maxDepth=50;'+s[a:b]+'\nresolve=recurseGetName');return l
if __name__=='__main__':unittest.main()
