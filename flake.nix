{
  description = "";

  # `tack init` populates ./.tack with your pins
  outputs =
    { ... }@args:
    let
      inputs = (import ./.tack) { overrides = args.tackOverrides or { }; };

      inherit (inputs) nixpkgs;
      inherit (nixpkgs) lib;
      forAllSystems = lib.genAttrs (lib.systems.doubles.linux ++ lib.systems.doubles.darwin);
      pkgsFor = system: nixpkgs.legacyPackages.${system} or (import nixpkgs { inherit system; });

    in
    {
      devShells = forAllSystems (
        system:
        let
          pkgs = pkgsFor system;
          riscv32-toolchain = import nixpkgs {
            localSystem = system;
            crossSystem.config = "riscv32-none-elf";
          };
        in
        {
          default = pkgs.mkShell {
            packages = [
              riscv32-toolchain.buildPackages.gcc
            ];
          };
        }
      );
    };
}
