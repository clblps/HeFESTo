# Compiles HeFESTo on macOS (Apple chip, Homebrew gfortran and NLopt) and on Linux, including Ubuntu
# under Windows (WSL): type make.  make clean removes the compiled objects, e.g. after changing compiler.
# Flags and link line: CLB, 27 November 2026 (link-time optimization; see test-speed/README.md).

#  Compiler and libraries, chosen for the system make runs on
ifeq ($(shell uname -s),Darwin)
#  macOS: Homebrew's gfortran by its full path, so that an old /usr/local/bin/gfortran or a conda
#  compiler is never picked up; LAPACK and BLAS from Apple's Accelerate; system libraries from the SDK
#  that xcrun finds (works with the command-line tools alone); NLopt from Homebrew.
CFT     = /opt/homebrew/bin/gfortran
LDR     = /opt/homebrew/bin/gfortran
LIBS    = -framework Accelerate -isysroot $(shell xcrun --show-sdk-path) -L/opt/homebrew/lib -lnlopt
STATIC  = -static-libgfortran -static-libgcc
else
#  Linux and WSL: gfortran, libnlopt-dev, liblapack-dev, libblas-dev from the package manager.
#  On a cluster, give the library location on the make line:
#  make LIBS="-L$HOME/local/lib -Wl,-rpath,$HOME/local/lib -lnlopt -llapack -lblas -lm"
CFT     = gfortran
LDR     = gfortran
LIBS    = -lnlopt -llapack -lblas -lm
STATIC  =
endif

FFLAGS    = -ffixed-line-length-132 -fimplicit-none -fno-automatic -Ofast -g -Wall -Wno-tabs -fbacktrace -flto=auto -funroll-loops
FFLAGSco2 = -O0
LFLAGS    = -flto=auto -Ofast

COMMAND = main

.f.o :
	$(CFT) $(FFLAGS) $*.f -c

%.o : %.f90
	$(CFT) $(FFLAGSco2) -c  $<

MAIN = main.o

SUBS = \
readin.o formula.o atomset.o func.o nform.o \
gspec.o volume.o therm.o parset.o pressure.o \
gamset.o dfunc.o cp.o Etherm.o Ctherm.o Ftherm.o \
dossetup.o Heat.o Ener.o Helm.o thetacal.o \
svdsub.o matprint.o ourlog.o writeout.o \
cformula.o idchar.o nmchar.o transpose.o newfrm3.o lagscomp.o \
therml.o aliqset.o volumel.o pressurel.o Ftotsubl.o \
parse.o dkron.o spinrem.o entrop.o \
qr19.o vred.o const.o tform.o valid.o \
depth.o vdos.o vcon.o vdosm.o moms.o \
Ztherm.o Wav.o PTfind.o \
regread.o sitered.o back.o Ftotsub.o sform.o tracesub.o \
lagcomp.o phaseadd.o setup.o petsub.o physub.o \
gibmin.o restore.o newfrm.o qcalc.o ssave.o \
landau.o landauqr.o landaucr.o hugoniot.o bserch.o neville.o \
chkderlps.o hessian.o hessmin.o hessfunc.o hesspot.o \
nlmin_L.o myfunc.o myconstraint.o validc.o cage.o caget.o cages.o \
nlfeas.o nlfeasopt.o myfeas.o myconfeas.o \
zeroin.o zeroint.o nlmin_V.o myvol.o \
tlindeman.o asqrt.o sfunc.o dsfunc.o myvoll.o nlmin_VL.o \
Tspin.o vfunc.o dvfunc.o Prange.o Tlfeas.o Plfeas.o hev.o stishtran.o thermlel.o thermlig.o \
dfac.o dsort.o dqagse.o d1mach.o dqelg.o dqk21.o dqpsrt.o hillert.o thermg.o Ftotsubg.o \
Ftotsubw.o pressurew.o volumew.o thermw.o nlmin_vw.o myvolw.o \
calpre.o evai95_lps.o fdescr.o ilnobl.o lejust.o calsct.o ifnobl.o apxsct.o gausse.o videal.o vmurnaghan.o \
volumeh.o thermh.o Ftotsubh.o splie2.o splin2.o spline.o splint.o hsetup.o eoswater.o icebcc.o \
go2gasfunc.o gh2gasfunc.o pressureh.o \
Def_constants.o Def_variables.o helmholtz_dimless.o helmholtz_deriv.o deriv_disfonc.o deriv_expfonc.o Properties.o \
Ftotsubco2.o thermco2.o volumeco2.o pressureco2.o liqset.o

$(COMMAND): $(MAIN) $(SUBS)
	$(LDR) $(LFLAGS) -o $(COMMAND) $(STATIC) $(MAIN) $(SUBS) $(LIBS)

.PHONY: clean
clean:
	rm -f *.o *.mod
