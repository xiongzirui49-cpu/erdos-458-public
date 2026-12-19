namespace TwinAP7

def offsets : List Nat := [6,10,18,22,30,34,42,46,54,58,66,70,78,82,90,94,102]
def evenCenterComplement (r n : Nat) : Bool :=
  offsets.all fun h =>
    let c := r+h/2
    n%8 != (c*c+7)%8 ||
      [0,9,36,63].all (fun z => (n+z)%81 != c*c%81)

def goodCount (r : Nat) : Nat :=
  ((List.range' 7 54 12).filter (evenCenterComplement r)).length

set_option maxRecDepth 12000 in
set_option maxHeartbeats 6000000 in
theorem at_least_two :
    (List.range' 5 54 6).all (fun r => decide (2 ≤ goodCount r)) = true := by
  decide

end TwinAP7
#print axioms TwinAP7.at_least_two
