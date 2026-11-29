import Lake
open Lake DSL

package genebudget {
  -- add any package configuration here
}

lean_lib GeneBudget {
  -- add any library configuration here
}

@[default_target]
lean_exe genebudget {
  root := `Main
}
