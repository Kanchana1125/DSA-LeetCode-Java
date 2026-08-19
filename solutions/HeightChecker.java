class Solution {
    public int heightChecker(int[] heights) {
         int[] h2 = heights.clone();
        Arrays.sort(h2);

        int c=0;
        int n=heights.length;
        for(int i=0;i<=n-1;i++)
        {
                if(heights[i]!=h2[i])
                {
                    c++;
                }
            
        }
        return c;
    }
}