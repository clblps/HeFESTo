# Installing HeFESTo on Linux

CLB – October 1, 2026

On Ubuntu or Debian, follow Part 2 (steps 4 to 8) of Install-Windows.md, in this folder. You can skip the first line of step 4.

On other distributions, install gfortran, make, git, NLopt, LAPACK and BLAS with your package manager, then continue from step 5. For example:

Fedora:

```
sudo dnf install -y gcc-gfortran make git nlopt-devel lapack-devel blas-devel
```

Arch:

```
sudo pacman -S gcc-fortran make git nlopt lapack blas
```

If you are at home in a terminal, Experienced-users.md, in this folder, is the short version, with the folder layout that the exercises and the plotting script expect.
