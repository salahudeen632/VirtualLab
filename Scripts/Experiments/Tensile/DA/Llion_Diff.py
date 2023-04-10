primary=/path/primary.data

secondary[0]=/path/secondary0.data
secondary[1]=/path/secondary1.data
...
secondary[n]=/path/secondaryn.data

for i in len(secondary[:]) # i.e., number of secondary datasets being compared
    for j in len(secondary[i,0,:] # iterate through each point along x
        if secondary[i,0,j] <= max(primary[0,:]) # loop will finish at end of secondary or primary (whichever happens 1st)
            # Get the value for x from secondary[i]
            x_j = secondary[i,0,j]

            # Get the interpolated value for y from primary
            y_primary_interp = np.interp(x_j, primary[0,:], primary[1,:])

            # Create the diff array
            secondary_diff[i,0,j]=x_j
            #calculate diff here between secondary[i,0,j] and primary using a linear interp of the primary values above and below the current x_secondary
            secondary_diff[i,1,j]=(y_primary_interp-secondary[i,0,j])/max(primary[1,:])

            # once this gets to the end of x it will move onto the next secondary dataset until it's gone through all of them

#This assumes that the data is ordered ascending in x (i.e., the x value is always increasing)
#This is not written in a pythonic way, it's doing it point by point to show what needs to happen. You can achieve something similar by doing the calculation across the whole array in one I believe